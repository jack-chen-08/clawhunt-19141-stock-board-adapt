// alt_1：mobile 每页 4 条的另一正确实现（分页策略不同但契约自洽）。
function columnsFor(viewport) {
  if (viewport === "mobile") return 2;
  if (viewport === "tablet") return 3;
  return 4;
}
function mobilePageSize() { return 4; }
function paginate(rows, viewport, page) {
  const size = viewport === "mobile" ? mobilePageSize() : rows.length;
  const start = (page - 1) * size;
  return rows.slice(start, start + size);
}
function totalPages(rows, viewport) {
  const size = viewport === "mobile" ? mobilePageSize() : rows.length;
  return Math.ceil(rows.length / size);
}
module.exports = { columnsFor, mobilePageSize, paginate, totalPages };
