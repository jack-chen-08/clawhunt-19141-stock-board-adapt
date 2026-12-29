// starter：布局适配未完成，列数与分页存在跨端 bug。
function columnsFor(viewport) {
  if (viewport === "mobile") return 3;   // BUG: mobile 应为 2 列
  if (viewport === "tablet") return 3;
  return 4;
}

function mobilePageSize() { return 3; }

function paginate(rows, viewport, page) {
  const size = viewport === "mobile" ? mobilePageSize() : rows.length;
  const start = page * size;              // BUG: page 从 1 起，多跳一页
  return rows.slice(start, start + size);
}

function totalPages(rows, viewport) {
  const size = viewport === "mobile" ? mobilePageSize() : rows.length;
  return Math.ceil(rows.length / size);
}
module.exports = { columnsFor, mobilePageSize, paginate, totalPages };
