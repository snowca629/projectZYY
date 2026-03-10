Component({
  properties: {
    items: {
      type: Array,
      value: []
    }
  },
  methods: {
    onTap(e) {
      const { key, url } = e.currentTarget.dataset;
      this.triggerEvent("itemtap", { key, url });
    }
  }
});
