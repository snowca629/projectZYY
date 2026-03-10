Component({
  properties: {
    placeholder: {
      type: String,
      value: "输入中药名，如：人参、当归"
    },
    value: {
      type: String,
      value: ""
    }
  },

  data: {
    inputValue: ""
  },

  lifetimes: {
    attached() {
      this.setData({
        inputValue: this.data.value
      });
    }
  },

  methods: {
    onInput(e) {
      const value = e.detail.value;
      this.setData({ inputValue: value });
      this.triggerEvent("input", { value });
    },

    onSearch() {
      const value = this.data.inputValue;
      this.triggerEvent("search", { value });
    },

    onClear() {
      this.setData({ inputValue: "" });
      this.triggerEvent("input", { value: "" });
      this.triggerEvent("clear", {});
    }
  }
});