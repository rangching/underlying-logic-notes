// ============================================================
//  影片連結（由 site_writeback.py 自動回寫，也可以手動改）
//  youtube ：影片 ID 或網址      short  ：直式重點版（Shorts）ID
//  duration：片長 "6:35"          sections：各小節開始秒數（數量＝小節數），null 用 content.js 預估
//  noVoice ：無旁白版 ID          mp4    ：自架 MP4（沒有 YouTube 時才用）
// ============================================================

window.SERIES_PLAYLIST = "https://www.youtube.com/playlist?list=PLRBwGzR9CMkQ"; // 系列播放清單網址（公開或不公開後才填）
window.SERIES_TRAILER = "";  // 系列前導片 ID（延續型系列）

window.VIDEO_LINKS = {
  u01: { youtube: "bYsPH96Icqk", mp4: "", duration: "9:25", sections: [23.9, 69.9, 118.1, 184.6, 267.9, 349.6, 404.6, 469.4], noVoice: "", short: "" },
  u02: { youtube: "HZQ5vP5bF84", mp4: "", duration: "9:51", sections: [24.4, 72.8, 132.5, 181, 231.8, 325.3, 417.7, 494.9], noVoice: "", short: "" },
  u03: { youtube: "v9BMeO1lDLA", mp4: "", duration: "9:43", sections: [24.4, 74, 135.2, 213, 289.3, 354.3, 432.7, 491.4], noVoice: "", short: "" },
  u04: { youtube: "tfkLUxjiijc", mp4: "", duration: "9:40", sections: [24.4, 71, 131.4, 192.8, 249.9, 303.5, 378.4, 480.7], noVoice: "", short: "" },
  u05: { youtube: "nO7rFbSDUyk", mp4: "", duration: "9:31", sections: [24.4, 76.6, 139.2, 201.3, 261.3, 311.6, 368.6, 477], noVoice: "", short: "" },
  u06: { youtube: "o0t5LlLe9U0", mp4: "", duration: "9:41", sections: [25.3, 99.8, 153.6, 200.8, 259.1, 317.8, 400, 480.6], noVoice: "", short: "" },
  u07: { youtube: "ILfOORyweaI", mp4: "", duration: "9:44", sections: [25.7, 90.1, 150.9, 204.7, 264.9, 320.7, 394.4, 490.8], noVoice: "", short: "" },
  u08: { youtube: "i_3beVVDoxs", mp4: "", duration: "9:35", sections: [23.2, 90.8, 148.4, 201.9, 256.3, 313.8, 385.4, 483.6], noVoice: "", short: "" },
  u09: { youtube: "_xVUrrL_vGc", mp4: "", duration: "9:35", sections: [25.5, 77, 142.6, 195.8, 264, 337.7, 416.6, 478.6], noVoice: "", short: "" },
  u10: { youtube: "G1_semZikcQ", mp4: "", duration: "9:32", sections: [27.7, 98.8, 166.1, 224.3, 299.5, 360.8, 425.7, 479.2], noVoice: "", short: "" },
  u11: { youtube: "ftnoIUizVDs", mp4: "", duration: "9:38", sections: [25.1, 85.2, 139.3, 200, 263.5, 329.7, 421.9, 478.6], noVoice: "", short: "" },
  u12: { youtube: "ltQXkAg98WE", mp4: "", duration: "9:44", sections: [26.1, 87.7, 138.8, 207.3, 266.5, 342.3, 417, 483.6], noVoice: "", short: "" },
  u13: { youtube: "zorJPmZqlZQ", mp4: "", duration: "8:54", sections: [24.9, 83, 126.6, 190.3, 241.3, 310, 380.7, 444.6], noVoice: "", short: "" },
  u14: { youtube: "wk5nUwxEiGo", mp4: "", duration: "9:26", sections: [26, 81.4, 144.8, 200.9, 260.2, 332.7, 404.2, 472.1], noVoice: "", short: "" },
  u15: { youtube: "FIooExiB3KQ", mp4: "", duration: "9:01", sections: [28.5, 78.2, 118.3, 161, 214.7, 287.1, 347.7, 408.9], noVoice: "", short: "" },
  u16: { youtube: "U7etXqBpzTU", mp4: "", duration: "9:12", sections: [25.6, 65.2, 118.3, 181.6, 243, 297.7, 370.1, 454], noVoice: "", short: "" },
  u17: { youtube: "TWA3woFIpL8", mp4: "", duration: "9:01", sections: [29.3, 91.7, 132.6, 184.8, 242.4, 312.5, 365.4, 425.4], noVoice: "", short: "" },
  u18: { youtube: "1ZUjqf7S6hA", mp4: "", duration: "9:18", sections: [26.3, 72.5, 124.2, 191.1, 247.9, 315.2, 389.8, 466.9], noVoice: "", short: "" },
  u19: { youtube: "mm7-eNU83ZI", mp4: "", duration: "8:58", sections: [28.3, 77.6, 137.5, 194.3, 253.1, 304.2, 359.4, 434.1], noVoice: "", short: "" },
  u20: { youtube: "8kW980xOZ-M", mp4: "", duration: "9:08", sections: [29.7, 91, 143.7, 182.9, 236.6, 315.3, 371.2, 441.7], noVoice: "", short: "" },
  u21: { youtube: "tHOwJmtG--Q", mp4: "", duration: "9:16", sections: [26.8, 70.7, 115.9, 173.4, 232.7, 316.6, 383.3, 462.2], noVoice: "", short: "" },
  u22: { youtube: "FfjQYJK4v5I", mp4: "", duration: "9:39", sections: [28.7, 101.3, 152.8, 209.1, 266.4, 332.5, 413.3, 475.8], noVoice: "", short: "" },
  u23: { youtube: "6FWXtCB7tGw", mp4: "", duration: "9:35", sections: [33, 94.1, 141.1, 183.4, 256.6, 308.3, 381.7, 453.2], noVoice: "", short: "" },
  u24: { youtube: "ziD8v0Qbl3U", mp4: "", duration: "9:12", sections: [25.6, 69.7, 118.3, 174.9, 241, 315.6, 365, 450.4], noVoice: "", short: "" },
  u25: { youtube: "7Zf96nu0voM", mp4: "", duration: "9:22", sections: [29.6, 94.3, 149.2, 192.9, 255.2, 315.4, 375.6, 456.3], noVoice: "", short: "" },
  u26: { youtube: "28ipNMaWAWw", mp4: "", duration: "9:20", sections: [30.1, 88.6, 126.2, 188.9, 240.9, 304, 370.4, 451.3], noVoice: "", short: "" },
  u27: { youtube: "h6L8fTNpo-0", mp4: "", duration: "9:28", sections: [30.1, 79.1, 121.3, 167.1, 234.1, 296.3, 372.3, 455.5], noVoice: "", short: "" },
  u28: { youtube: "f0JK3a4pqlc", mp4: "", duration: "10:06", sections: [27.6, 83.4, 152.8, 201.8, 262.9, 333, 436.5, 510.4], noVoice: "", short: "" },
  u29: { youtube: "paMaMHrilFA", mp4: "", duration: "9:23", sections: [27.5, 76.1, 125.5, 185.2, 243.4, 299.8, 380.4, 458.5], noVoice: "", short: "" },
  u30: { youtube: "8_2INK_tXVg", mp4: "", duration: "9:32", sections: [33, 86.1, 150, 211.2, 258.5, 322.4, 366.2, 441.9], noVoice: "", short: "" },
  u31: { youtube: "6n6mb0ZTKlQ", mp4: "", duration: "9:35", sections: [26.7, 91.2, 137.2, 186.8, 236.4, 316.1, 391.8, 455.7], noVoice: "", short: "" }
};
