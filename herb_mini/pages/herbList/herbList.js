Page({
  data: {
    herbs: [],
    loading: true,
    keyword: ''
  },

  onLoad(options) {
    const keyword = options.keyword || '';
    if (keyword) {
      this.setData({ keyword });
      this.searchHerbs(keyword);
    } else {
      this.fetchAllHerbs();
    }
  },

  fetchAllHerbs() {
    this.setData({ loading: true });
    wx.request({
      url: 'http://127.0.0.1:5000/herbs',
      method: 'GET',
      success: (res) => {
        this.setData({
          herbs: res.data || [],
          loading: false
        });
      },
      fail: (err) => {
        console.error("请求失败：", err);
        this.setData({ loading: false });
        wx.showToast({ title: '加载失败', icon: 'none' });
      }
    });
  },

  searchHerbs(keyword) {
    this.setData({ loading: true });
    wx.request({
      url: 'http://127.0.0.1:5000/search',
      method: 'GET',
      data: { q: keyword },
      success: (res) => {
        if (res.data.list) {
          this.setData({
            herbs: res.data.list,
            loading: false
          });
        } else {
          this.setData({
            herbs: [],
            loading: false
          });
          wx.showToast({ title: res.data.error || '未找到相关药材', icon: 'none' });
        }
      },
      fail: (err) => {
        console.error("搜索失败：", err);
        this.setData({ loading: false });
        wx.showToast({ title: '搜索失败', icon: 'none' });
      }
    });
  },

  goToDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({
      url: `/pages/herbDetail/herbDetail?id=${id}`
    });
  }
});