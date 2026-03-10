Page({
  data: {
    img: "",
    results: []
  },

  onLoad(options) {
    // 对接收到的图片路径进行解码
    const img = decodeURIComponent(options.img || "");
    const res = JSON.parse(decodeURIComponent(options.res || "{}"));
    
    // 预处理结果数据，添加百分比字符串
    const processedResults = (res.predictions || []).map(item => ({
      ...item,
      confidenceText: `${(item.confidence * 100).toFixed(1)}%`
    }));
    
    this.setData({ 
      img, 
      results: processedResults 
    });

    // 如果第一个结果的置信度大于 0.9，且存在 herb_num，则跳转详情
    // 注意：这里保留直接跳转逻辑，但用户如果想看结果页，可能需要调高阈值
    if (processedResults.length > 0 && processedResults[0].confidence > 0.95 && processedResults[0].herb_num) {
      wx.redirectTo({
        url: `/pages/herbDetail/herbDetail?id=${processedResults[0].herb_num}`
      });
    }
  },

  // 用户点击某个候选结果时跳转
  goDetail(e) {
    const herbNum = e.currentTarget.dataset.herbnum;
    if (herbNum) {
      wx.navigateTo({
        url: `/pages/herbDetail/herbDetail?id=${herbNum}`
      });
    }
  },

  // 重新拍摄
  goBack() {
    wx.navigateBack();
  }
});