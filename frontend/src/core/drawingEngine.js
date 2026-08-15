export const drawingEngine = {
  init(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.isDrawing = false;
    this.currentColor = '#6C63FF';
    this.lineWidth = 5;

    this.ctx.lineCap = 'round';
    this.ctx.lineJoin = 'round';

    this._bindEvents();
  },

  setColor(color) {
    this.currentColor = color;
  },

  setLineWidth(width) {
    this.lineWidth = width;
  },

  clear() {
    if (!this.ctx || !this.canvas) return;
    this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
  },

  _bindEvents() {
    if (!this.canvas) return;

    const start = (e) => {
      this.isDrawing = true;
      const rect = this.canvas.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      this.ctx.beginPath();
      this.ctx.moveTo(clientX - rect.left, clientY - rect.top);
    };

    const draw = (e) => {
      if (!this.isDrawing) return;
      const rect = this.canvas.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      this.ctx.strokeStyle = this.currentColor;
      this.ctx.lineWidth = this.lineWidth;
      this.ctx.lineTo(clientX - rect.left, clientY - rect.top);
      this.ctx.stroke();
    };

    const stop = () => {
      this.isDrawing = false;
    };

    this.canvas.addEventListener('mousedown', start);
    this.canvas.addEventListener('mousemove', draw);
    this.canvas.addEventListener('mouseup', stop);
    this.canvas.addEventListener('mouseleave', stop);

    this.canvas.addEventListener('touchstart', start);
    this.canvas.addEventListener('touchmove', draw);
    this.canvas.addEventListener('touchend', stop);
  }
};
