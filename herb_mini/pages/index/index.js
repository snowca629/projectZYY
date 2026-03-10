Page({
  data: {
    query: "",
    // 首页功能宫格
    features: [
      { key: "search", title: "名称搜索", sub: "输入中药名快速检索", icon: "🔍", url: "" },
      { key: "camera", title: "拍照识别", sub: "上传药材图片智能识别", icon: "📷", url: "" },
      { key: "herbList", title: "中草药大全", sub: "浏览已收录的全部药材", icon: "📚", url: "" },
      { key: "recommend", title: "每日养生", sub: "查看今日养生搭配", icon: "🍵", url: "" }
    ],
    // 今日推荐展示文案（可与后端联动）
    todayRecommend: {
      title: "今日清肝明目茶",
      desc: "菊花搭配决明子，舒缓用眼疲劳，适合久坐用眼人群。"
    }
  },

  // 宫格点击处理
  onFeatureTap(e) {
    const { key } = e.detail;
    switch (key) {
      case "search":
        wx.showToast({ title: "请在上方输入框搜索", icon: "none" });
        break;
      case "camera":
        this.takePhoto(); // 调用统一的拍照识别方法
        break;
      case "herbList":
        this.goToHerbList();
        break;
      case "recommend":
        this.goRecommend();
        break;
    }
  },

  // 输入框绑定
  onInput(e) {
    this.setData({ query: e.detail.value });
  },

  // 搜索功能对接数据库
  onSearch() {
    const keyword = this.data.query.trim();
    if (!keyword) {
      wx.showToast({ title: "请输入搜索内容", icon: "none" });
      return;
    }
    // 直接传递关键词，由 herbList 页面处理搜索
    wx.navigateTo({
      url: `/pages/herbList/herbList?keyword=${keyword}`
    });
  },

  // 跳转每日养生推荐
  goRecommend() {
    wx.navigateTo({
      url: "/pages/recommend/recommend"
    });
  },

  // 统一的拍照识别逻辑
  takePhoto() {
    const that = this;
    // 使用原生 chooseImage，它会自动处理“拍照”和“从相册选择”的菜单
    wx.chooseImage({
      count: 1,
      sizeType: ['compressed'], // 关键：使用压缩图，提升相册上传稳定性
      sourceType: ['album', 'camera'], // 统一支持相册和拍照
      success(res) {
        const tempFilePath = res.tempFilePaths[0];
        wx.showLoading({ title: '正在识别...', mask: true });
        
        // 执行上传
        wx.uploadFile({
          url: "http://127.0.0.1:5000/predict",
          filePath: tempFilePath,
          name: "file",
          success(uploadRes) {
            wx.hideLoading();
            try {
              const data = JSON.parse(uploadRes.data);
              // 跳转到结果页展示图片和识别结论
              // 对 tempFilePath 进行编码，防止路径中的特殊字符导致解析失败
              wx.navigateTo({
                url: `/pages/result/result?img=${encodeURIComponent(tempFilePath)}&res=${encodeURIComponent(JSON.stringify(data))}`
              });
            } catch (e) {
              console.error("解析识别结果失败", e);
              wx.showToast({ title: "识别失败", icon: "none" });
            }
          },
          fail(err) {
            wx.hideLoading();
            console.error("上传失败：", err);
            wx.showToast({ title: "网络请求失败", icon: "none" });
          }
        });
      },
      fail(err) {
        // 用户取消选择时不报错
        if (err.errMsg.indexOf('cancel') === -1) {
          wx.showToast({ title: "选择图片失败", icon: "none" });
        }
      }
    });
  },

  // 进入草药大全
  goToHerbList() {
    wx.navigateTo({
      url: "/pages/herbList/herbList"
    });
  }
});
