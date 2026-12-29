// 跨端布局：按 viewport 返回列配置与 mobile 分页规则。
function columnsFor(viewport) {
  if (viewport === "mobile") return 2;   // mobile 两列卡片
  if (viewport === "tablet") return 3;
  return 4;                             // PC 全表四列
}

function mobilePageSize() { return 3; } // mobile 每页 3 条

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
