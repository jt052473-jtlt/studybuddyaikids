export const coloringEngine = {
  init(canvas, coloringData) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.data = coloringData || {
      sections: [
        { path: "M 50 50 H 150 V 150 H 50 Z", colored: false, color: "#FFF" },
        { path: "M 160 50 H 260 V 150 H 160 Z", colored: false, color: "#FFF" }
      ],
      highlightedIndex: 0
    };
    this.highlightNextRegion();
  },

  render() {
    if (!this.ctx || !this.canvas) return;
    const ctx = this.ctx;
    const w = this.canvas.width;
    const h = this.canvas.height;
    ctx.clearRect(0, 0, w, h);
    this.data.sections.forEach((section, i) => {
      const path = new Path2D(section.path);
      if (section.colored) {
        ctx.fillStyle = section.color;
        ctx.fill(path);
      }
      ctx.strokeStyle = i === this.data.highlightedIndex ? '#FFD700' : '#333';
      ctx.lineWidth = i === this.data.highlightedIndex ? 4 : 2;
      ctx.stroke(path);
    });
  },

  highlightNextRegion() {
    const next = this.data.sections.findIndex((s) => !s.colored);
    this.data.highlightedIndex = next === -1 ? null : next;
    this.render();
    return this.data.highlightedIndex;
  },

  colorRegion(index, color) {
    const section = this.data.sections[index];
    if (!section || section.colored) return false;
    section.colored = true;
    section.color = color === 'rainbow'
      ? `hsl(${Math.floor(Math.random() * 360)}, 70%, 60%)`
      : color;
    this.highlightNextRegion();
    return true;
  },

  isComplete() {
    return this.data.sections.every((s) => s.colored);
  },
};
