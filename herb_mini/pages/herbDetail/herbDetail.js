Page({
  data: {
    herb: {}
  },

  onLoad(options) {
    const id = options.id;
    wx.showLoading({ title: '加载中...' });
    wx.request({
      url: `http://127.0.0.1:5000/herb/${id}`,
      method: 'GET',
      success: (res) => {
        // 映射数据库字段到前端显示的字段名
        const data = res.data;
        const herbData = {
          herb_name: data.herb_name || '未知',
          herb_desc: data.herb_desc || data.herb_label || '暂无简介',
          herb_effect: data.herb_effect || '暂无功效说明',
          herb_usage: data.herb_usage || '请遵医嘱'
        };
        
        this.setData({
          herb: herbData
        });
        wx.hideLoading();
      },
      fail: (err) => {
        console.error("请求失败：", err);
        wx.hideLoading();
        wx.showToast({ title: '加载失败', icon: 'none' });
      }
    });
  }
});
