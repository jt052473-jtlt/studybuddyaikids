/**
 * Global Express Error Handler
 */
export function errorHandler(err, req, res, next) {
  console.error("[Backend Error]", err.stack || err.message || err);
  res.status(err.status || 500).json({
    error: true,
    message: err.message || "An unexpected error occurred. Please try again."
  });
}
