/**
 * COPPA Child Privacy & Safety Middleware
 * Strips PII fields from incoming request body and sets child safety headers.
 */
export function coppaMiddleware(req, res, next) {
  // Set COPPA & Child Safety Headers
  res.setHeader("X-COPPA-Compliant", "true");
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("X-Frame-Options", "DENY");

  if (req.body && typeof req.body === "object") {
    const forbiddenPiiKeys = ["email", "name", "fullName", "phone", "address", "location", "ssn", "age"];
    for (const key of forbiddenPiiKeys) {
      if (key in req.body) {
        delete req.body[key];
      }
    }
  }

  next();
}
