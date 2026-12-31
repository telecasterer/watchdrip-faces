// Gets the readings on Zepp OS 3 or later, from a file on the watch: the one WatchDrip+ Service keeps, or
// else the one of the WatchDrip+ watch app, which is started to refresh it. start() sets a timer running
// forceFetchInfo(), which hands anything new to the face's callbacks. See DEVELOPING.md.
import { getGlobal } from "../../shared/global";
import { WATCHDRIP_APP_ID, WF_INFO_FILE } from "../config/global-constants";
import { str2json } from "../../shared/data";
import { GRAPH_LIMIT, MMOLL_TO_MGDL } from "../config/constants";
import { WatchdripData } from "./watchdrip-data";
import { Graph } from "./graph/graph";
import { Viewport } from "./graph/viewport";
import { Path } from "../path";

const appId = WATCHDRIP_APP_ID;
const appIdService = 25977;
const SERVICE_STATUS_CACHE_MS = 30000;
// A service that will not start is not asked again before this.
const SERVICE_RESTART_MS = 30000;
const CONTROL_FILE = "control.dat";
const RESTART_FILE = "restart.dat";

function ab2str(buf) {
  const bytes = new Uint8Array(buf);
  let text = "";
  for (let i = 0; i < bytes.length; i += 512) {
    text += String.fromCharCode.apply(null, bytes.subarray(i, i + 512));
  }
  return text;
}

function str2ab(str) {
  const buffer = new ArrayBuffer(str.length);
  const bufferView = new Uint8Array(buffer);
  for (let i = 0; i < str.length; i++) {
    bufferView[i] = str.charCodeAt(i);
  }
  return buffer;
}

function readFileServiceStatus(fileName, options, size) {
  let file = null;
  try {
    const buffer = new Uint8Array(size);
    file = hmFS.open(fileName, hmFS.O_RDONLY, options);
    hmFS.read(file, buffer.buffer, 0, size);
    hmFS.close(file);
    file = null;
    const content = ab2str(buffer.buffer).replace(/\0/g, "");
    if (content !== null && content !== undefined && content.length > 0) {
      // Services before 2.2.1 write a word here, not the time of the reading.
      const time = Number(content);
      return time > 0 ? time : -1;
    }
  } catch (error) {
    if (file !== null) {
      try {
        hmFS.close(file);
      } catch (closeError) {
        console.log("Exception closing service status file " + closeError);
      }
    }
  }

  return -1;
}

function parseInfoJson(info) {
  try {
    const data = str2json(info);
    return data && typeof data === "object" ? data : null;
  } catch (error) {
    return null;
  }
}
function readInfoJson(fileName, options, size) {
  let file = null;
  try {
    const buffer = new Uint8Array(size);
    file = hmFS.open(fileName, hmFS.O_RDONLY, options);
    hmFS.read(file, buffer.buffer, 0, size);
    hmFS.close(file);
    file = null;
    const content = ab2str(buffer.buffer).replace(/\0/g, "");
    const data = parseInfoJson(content);
    if (
      data !== null &&
      data.bg !== null &&
      data.bg !== undefined &&
      data.bg.val !== null &&
      data.bg.val !== undefined
    ) {
      return data;
    }
  } catch (error) {
    if (file !== null) {
      try {
        hmFS.close(file);
      } catch (closeError) {
        console.log("Exception closing info file " + closeError);
      }
    }
  }

  return null;
}

export class WatchdripV3 {
  constructor() {
    this.screenType = hmSetting.getScreenType();
    this.globalNS = getGlobal();
    this.timeSensor = hmSensor.createSensor(hmSensor.id.TIME);
    this.watchdripData = new WatchdripData(this.timeSensor);
    this.lastTimeValue = "";
    this.lastBgTimeValue = 0;
    this.lastInfoUpdate = 0;
    this.lastInfoModified = 0;
    this.lastUpdateSuccessful = false;
    this.updatingData = false;
    this.intervalTimer = null;
    this.resumeCall = false;
    this.intervalTimerForce = null;
    this.nextUpdateTime = null;
    this.lastGraphDraw = this.timeSensor.utc - 10000;
    this.infoFile = new Path("full", WF_INFO_FILE);
    this.refreshGraph = true;
    this.graph = null;
    this.serviceStartedCache = null;
    this.serviceStartedCacheTime = 0;
    this.serviceBgTime = -1;
  }

  prepare() {}

  deactivateGraphRefresh() {
    this.refreshGraph = false;
  }

  start() {
    this.updatingData = false;
    this.nextUpdateTime = this.timeSensor.utc - 10000;

    if (this.isAOD()) {
      if (this.readValueInfo()) {
        if (this.updateWidgets()) {
          this.lastTimeValue = this.watchdripData.getTimeAgo(
            this.watchdripData.getBg().time,
          );
          this.lastBgTimeValue = this.watchdripData.getBg().time;
        }
      }
      if (this.intervalTimerForce === null) {
        this.updatingData = false;
        this.intervalTimerForce = this.globalNS.setInterval(() => {
          this.forceFetchInfo();
        }, 5000);
      }
    } else {
      hmUI.createWidget(hmUI.widget.WIDGET_DELEGATE, {
        resume_call: () => {
          if (this.onResume) this.onResume();
          this.serviceStartedCacheTime = 0;
          this.updatingData = false;
          if (this.readValueInfo()) {
            const actualValue = this.watchdripData.getTimeAgo(
              this.watchdripData.getBg().time,
            );
            if (this.lastBgTimeValue !== this.watchdripData.getBg().time) {
              if (this.updateWidgets()) {
                this.lastTimeValue = actualValue;
                this.lastBgTimeValue = this.watchdripData.getBg().time;
              }
            } else if (this.lastTimeValue !== actualValue) {
              if (this.updateTimesWidget()) {
                this.lastTimeValue = actualValue;
              }
            }
          } else {
            try {
              const actualValue = this.watchdripData.getTimeAgo(
                this.watchdripData.getBg().time,
              );
              if (this.lastTimeValue !== actualValue) {
                if (this.updateTimesWidget()) {
                  this.lastTimeValue = actualValue;
                }
              }
            } catch (error) {
              console.log("Exception updating the watchface " + error);
            }
          }

          if (this.intervalTimerForce === null) {
            this.updatingData = false;
            this.intervalTimerForce = this.globalNS.setInterval(() => {
              this.forceFetchInfo();
            }, 1000);
          }
        },
        pause_call: () => {
          this.widgetDelegateCallbackPauseCall();
        },
      });
    }
  }

  isAOD() {
    return this.screenType === hmSetting.screen_type.AOD;
  }

  widgetDelegateCallbackPauseCall() {
    if (this.intervalTimerForce !== null) {
      this.globalNS.clearInterval(this.intervalTimerForce);
      this.intervalTimerForce = null;
    }
    this.resumeCall = false;
    this.updatingData = false;
    this.updateFinish();
  }

  setUpdateValueWidgetCallback(callback) {
    this.updateValueWidgetCallback = callback;
  }

  setUpdateTimesWidgetCallback(callback) {
    this.updateTimesWidgetCallback = callback;
  }

  setOnUpdateLog(callback) {
    this.updateLogCallback = callback;
  }

  setOnUpdateStartCallback(callback) {
    this.onUpdateStartCallback = callback;
  }

  setOnUpdateFinishCallback(callback) {
    this.onUpdateFinishCallback = callback;
  }

  updateWidgets() {
    return this.updateValuesWidget() && this.updateTimesWidget();
  }

  updateValuesWidget() {
    try {
      if (typeof this.updateValueWidgetCallback === "function") {
        this.updateValueWidgetCallback(this.watchdripData);
        if (this.refreshGraph) {
          this.drawGraph();
        }
        return true;
      }
    } catch (error) {
      console.log("Exception updating values " + error);
    }
    return false;
  }

  updateTimesWidget() {
    try {
      if (typeof this.updateTimesWidgetCallback === "function") {
        this.updateTimesWidgetCallback(this.watchdripData);
        return true;
      }
    } catch (error) {
      console.log("Exception updating times " + error);
    }
    return false;
  }

  updateLog(value) {
    if (typeof this.updateLogCallback === "function") {
      this.updateLogCallback(value);
    }
  }

  updateStart() {
    if (typeof this.onUpdateStartCallback === "function" && !this.isAOD()) {
      this.onUpdateStartCallback();
    }
  }

  updateFinish() {
    if (typeof this.onUpdateFinishCallback === "function") {
      this.onUpdateFinishCallback(this.lastUpdateSuccessful);
    }
  }

  createGraph(x, y, width, height, lineStyles) {
    this.graph = new Graph(x, y, width, height, this.isAOD());
    this.graphLineStyles = lineStyles;
  }

  drawGraph() {
    if (this.graph === null) {
      return;
    }

    if (!this.graph.visibility) {
      this.graph.clear();
      return;
    }

    if (this.lastGraphDraw === this.watchdripData.getBg().time) {
      return;
    }

    const graphInfo = this.watchdripData.getGraph();
    if (graphInfo.start === "") {
      return;
    }
    this.lastGraphDraw = this.watchdripData.getBg().time;
    const viewportTop = this.watchdripData.getStatus().isMgdl
      ? GRAPH_LIMIT * MMOLL_TO_MGDL
      : GRAPH_LIMIT;
    this.graph.setViewport(
      new Viewport(graphInfo.start, graphInfo.end, 0, viewportTop),
    );
    const lines = {};
    graphInfo.lines.forEach((line) => {
      const name = line.name;
      if (name && name in this.graphLineStyles) {
        const lineStyle = this.graphLineStyles[name];
        if (lineStyle.color === "" && lineStyle.imageFile === "") {
          lineStyle.color = line.color;
        }
        let lineObj = {};
        lineObj.pointStyle = lineStyle;
        lineObj.points = line.points;
        lines[name] = lineObj;
      }
    });

    this.graph.setLines(lines);
    this.graph.draw();
  }

  // Whether the watch has the service, which is then the one source of readings.
  // One that has stopped is restarted, and its last reading stays on show.
  isServiceStarted(force = false) {
    if (
      !force &&
      this.serviceStartedCache !== null &&
      this.timeSensor.utc - this.serviceStartedCacheTime <
        SERVICE_STATUS_CACHE_MS
    ) {
      return this.serviceStartedCache;
    }

    const service = { appid: appIdService };
    const runningFileName = "serviceStarted.status";
    let started = false;
    this.serviceBgTime = -1;
    try {
      const [runningStat, runningError] = hmFS.stat(runningFileName, service);
      if (runningError === 0) {
        this.serviceBgTime = readFileServiceStatus(
          runningFileName,
          service,
          runningStat.size,
        );
      }
      const [, controlError] = hmFS.stat("serviceControl.status", service);
      if (controlError === 0) {
        started = true;
        if (runningError !== 0) {
          this.restartService();
        }
      } else if (runningError === 0) {
        // A service without the control file counts once it has sent a reading.
        const [, infoError] = hmFS.stat("info.json", service);
        started = infoError === 0;
      }
    } catch (error) {
      console.log("Exception checking the service " + error);
    }

    this.serviceStartedCache = started;
    this.serviceStartedCacheTime = this.timeSensor.utc;
    return started;
  }

  // A watch with readings from the service and none from the main app is taken
  // not to have the main app, which is then not started.
  isMainAppWanted() {
    return this.hasInfo(appId) || !this.hasInfo(appIdService);
  }

  hasInfo(appid) {
    try {
      const [, statError] = hmFS.stat("info.json", { appid });
      return statError === 0;
    } catch (error) {
      return false;
    }
  }

  // The time is kept in a file, as starting an app can rebuild the watchface.
  restartService() {
    const now = this.timeSensor.utc;
    if (Math.abs(now - this.readControl(RESTART_FILE)) < SERVICE_RESTART_MS) {
      return;
    }
    this.saveControl(now, RESTART_FILE);
    hmApp.startApp({
      appid: appIdService,
      url: "page/index",
      param: "restart_service",
    });
  }

  resetLastUpdate() {
    this.lastUpdateSuccessful = false;
  }

  forceFetchInfo() {
    if (!hmBle.connectStatus()) {
      try {
        let actualValue = this.watchdripData.getTimeAgo(
          this.watchdripData.getBg().time,
        );
        if (this.lastTimeValue != actualValue) {
          if (this.updateTimesWidget()) {
            this.lastTimeValue = actualValue;
          }
        }
      } catch (error) {
        console.log("Exception refreshing time value " + error);
      }
      return;
    }

    if (this.updatingData) return;

    if (this.isServiceStarted()) {
      if (this.nextUpdateTime <= this.timeSensor.utc) {
        this.resetLastUpdate();
        this.updatingData = true;
        if (this.readValueInfo()) {
          let actualValue = this.watchdripData.getTimeAgo(
            this.watchdripData.getBg().time,
          );
          if (this.lastBgTimeValue !== this.watchdripData.getBg().time) {
            if (this.updateWidgets()) {
              this.lastTimeValue = actualValue;
              this.lastBgTimeValue = this.watchdripData.getBg().time;
            }
          } else if (this.lastTimeValue != actualValue) {
            if (this.updateTimesWidget()) {
              this.lastTimeValue = actualValue;
            }
          }
        } else {
          try {
            let actualValue = this.watchdripData.getTimeAgo(
              this.watchdripData.getBg().time,
            );
            if (this.lastTimeValue != actualValue) {
              if (this.updateTimesWidget()) {
                this.lastTimeValue = actualValue;
              }
            }
          } catch (error) {
            console.log("Exception updating time value " + error);
          }
        }
        this.updatingData = false;
      } else {
        this.firstRun = false;
        try {
          let actualValue = this.watchdripData.getTimeAgo(
            this.watchdripData.getBg().time,
          );
          if (this.lastTimeValue != actualValue) {
            if (this.updateTimesWidget()) {
              this.lastTimeValue = actualValue;
            }
          }
        } catch (error) {
          console.log("Exception updating time value " + error);
        }
      }
    } else {
      let nextTime = this.readControl();
      if (nextTime > 0 && nextTime > this.nextUpdateTime)
        this.nextUpdateTime = nextTime;

      if (this.nextUpdateTime <= this.timeSensor.utc) {
        this.resetLastUpdate();
        this.updatingData = true;
        this.nextUpdateTime = this.timeSensor.utc + 10000;
        if (this.isMainAppWanted()) {
          this.saveControl(this.nextUpdateTime);
          hmApp.startApp({
            appid: WATCHDRIP_APP_ID,
            url: "page/index",
            param: "update_local",
          });
          this.nextUpdateTime = this.timeSensor.utc + 10000;
          this.saveControl(this.nextUpdateTime);
        }
        if (this.readValueInfo()) {
          let actualValue = this.watchdripData.getTimeAgo(
            this.watchdripData.getBg().time,
          );
          if (this.lastBgTimeValue !== this.watchdripData.getBg().time) {
            if (this.updateWidgets()) {
              this.lastTimeValue = actualValue;
              this.lastBgTimeValue = this.watchdripData.getBg().time;
            }
          } else if (this.lastTimeValue != actualValue) {
            if (this.updateTimesWidget()) {
              this.lastTimeValue = actualValue;
            }
          }
        } else {
          try {
            let actualValue = this.watchdripData.getTimeAgo(
              this.watchdripData.getBg().time,
            );
            if (this.lastTimeValue != actualValue) {
              if (this.updateTimesWidget()) {
                this.lastTimeValue = actualValue;
              }
            }
          } catch (error) {
            console.log("Exception updating time value " + error);
          }
        }
        this.updatingData = false;
      } else {
        try {
          let actualValue = this.watchdripData.getTimeAgo(
            this.watchdripData.getBg().time,
          );
          if (this.lastTimeValue != actualValue) {
            if (this.updateTimesWidget()) {
              this.lastTimeValue = actualValue;
            }
          }
        } catch (error) {
          console.log("Exception updating time value " + error);
        }
      }
    }
  }

  readControl(fileName = CONTROL_FILE) {
    try {
      const destinationBuffer = new Uint8Array(100);
      const file = hmFS.open(fileName, hmFS.O_RDONLY);
      hmFS.read(file, destinationBuffer.buffer, 0, 100);
      hmFS.close(file);
      const content = ab2str(destinationBuffer.buffer).replace(/\0/g, "");
      if (content) {
        return Number(content);
      }
    } catch (error) {
      console.log(
        "Exception reading control file " + error + " AOD " + this.isAOD(),
      );
    }
    return 0;
  }

  saveControl(value, fileName = CONTROL_FILE) {
    try {
      const stringBuffer = str2ab(value.toString());
      const sourceBuffer = new Uint8Array(stringBuffer);
      const file = hmFS.open(fileName, hmFS.O_CREAT | hmFS.O_WRONLY);
      hmFS.write(file, sourceBuffer.buffer, 0, sourceBuffer.length);
      hmFS.close(file);
    } catch (error) {
      console.log(
        "Exception writing control file " + error + " AOD " + this.isAOD(),
      );
    }
  }

  readValueInfo() {
    try {
      if (this.isServiceStarted(true)) {
        const fileName = "info.json";
        const [fileStat, statError] = hmFS.stat(fileName, {
          appid: appIdService,
        });
        if (statError === 0) {
          // The file time counts too, in case the service writes the reading's
          // time before the reading itself.
          if (
            (this.serviceBgTime !== -1 &&
              this.serviceBgTime !== this.lastInfoUpdate) ||
            fileStat.mtime !== this.lastInfoModified
          ) {
            const data = readInfoJson(
              fileName,
              {
                appid: appIdService,
              },
              fileStat.size,
            );
            if (data !== null) {
              this.watchdripData.setData(data);
              this.watchdripData.timeDiff = 0;
              this.nextUpdateTime = this.watchdripData.getBg().time + 65000;
              this.lastInfoUpdate = this.serviceBgTime;
              this.lastInfoModified = fileStat.mtime;
              return true;
            }
          } else if (this.lastBgTimeValue !== this.watchdripData.getBg().time) {
            return true;
          }
        }
      } else {
        // The main WatchDrip+ watch app, which many watches do not have.
        const fileName = "info.json";
        const [fileStat, statError] = hmFS.stat(fileName, { appid: appId });
        let data = null;
        if (statError === 0) {
          data = readInfoJson(fileName, { appid: appId }, fileStat.size);
        }
        if (data === null) {
          try {
            data = this.infoFile.fetchJSON();
          } catch (error) {
            data = null;
          }
        }
        if (data) {
          this.watchdripData.setData(data);
          this.watchdripData.timeDiff = 0;
          this.nextUpdateTime = this.watchdripData.getBg().time + 305000;
          if (this.nextUpdateTime <= this.timeSensor.utc) {
            const nextTime = this.readControl();
            if (nextTime === 0) {
              this.saveControl(this.nextUpdateTime);
            } else if (this.nextUpdateTime < nextTime) {
              this.nextUpdateTime = nextTime;
            }
          } else {
            this.saveControl(this.nextUpdateTime);
          }
          return true;
        }
        return this.readLastServiceInfo();
      }
    } catch (error) {
      console.log("Exception readValueInfo " + error);
    }
    return false;
  }

  // The last reading of a service that is off, which shows as old in time.
  readLastServiceInfo() {
    const service = { appid: appIdService };
    const [fileStat, statError] = hmFS.stat("info.json", service);
    if (statError !== 0) {
      return false;
    }
    const data = readInfoJson("info.json", service, fileStat.size);
    if (data === null) {
      return false;
    }
    this.watchdripData.setData(data);
    this.watchdripData.timeDiff = 0;
    return true;
  }

  destroy() {
    if (this.intervalTimerForce != null) {
      this.globalNS.clearInterval(this.intervalTimerForce);
      this.intervalTimerForce = null;
    }
    this.watchdripData = null;
    if (this.graph !== null) {
      this.graph.clear();
    }
    this.graph = null;
  }
}
