Page({
  data: {
    query: "",
    results: []
  },

  onLoad(options) {
    const query = options.query || "";
    this.setData({ query });

    // 假数据，后期改成请求服务器
    const fakeResults = [
      { name: "人参" },
      { name: "黄芪" },
      { name: "枸杞" }
    ];

    this.setData({ results: fakeResults });
  }
});
