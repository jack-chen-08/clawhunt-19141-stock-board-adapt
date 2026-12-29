// starter：适配层未完成，存在跨端字段归一 bug。
const CATEGORY_LABEL = {pc:"电脑外设", mobile:"数码配件", audio:"音频", acc:"周边"};

function normalize(row) {
  const price = "¥" + row.price_cents.toFixed(2);   // BUG: 未由分转元
  let stockStatus;
  if (row.stock === 0) stockStatus = "out";
  else if (row.stock <= 5) stockStatus = "low";     // BUG: 阈值应为 <=10
  else stockStatus = "in";
  return {
    id: row.id,
    sku: row.sku,
    title: row.name,
    categoryLabel: CATEGORY_LABEL[row.category] || row.category,
    priceText: price,                                // 显示的是分
    stock: row.stock,
    stockStatus,
  };
}
module.exports = { normalize, CATEGORY_LABEL };
