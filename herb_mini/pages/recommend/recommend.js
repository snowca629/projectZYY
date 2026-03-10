Page({
  data: {
    title: '',
    desc: '',
    advice: ''
  },

  onLoad(options) {
    this.setData({
      title: options.title,
      desc: options.desc,
      advice: this.generateAdvice(options.title)
    });
  },

  generateAdvice(title) {
    const advices = {
      "春季养肝套餐": "春季宜养肝，多吃绿色蔬菜，保持心情舒畅，适量运动。",
      "夏季清心套餐": "夏季易心火旺盛，应以清心、祛暑为主，少食辛辣油腻。",
      "秋季润肺套餐": "秋季气候干燥，宜滋阴润肺，多食梨、百合等润肺食材。",
      "冬季温补套餐": "冬季寒冷，应温补肾阳，适量食用羊肉、黄芪等温补食材。"
    };
    return advices[title] || "根据节气和体质调整饮食，保持平衡。";
  }
})
