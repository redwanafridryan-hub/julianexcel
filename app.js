/**
 * Julian — Interactive Portfolio Script
 */
const SITE_CONFIG = {
  email: "juliangrey.me@gmail.com",
  whatsappUrl: "https://wa.me/8801304760425",
  samplePdfUrl: "assets/work-samples.pdf",
};

console.log("Julian portfolio loaded");
document.addEventListener("DOMContentLoaded", () => {
  const y = document.getElementById("currentYear");
  if (y) y.textContent = String(new Date().getFullYear());
});
