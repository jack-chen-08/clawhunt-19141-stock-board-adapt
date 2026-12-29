// 跨端字段归一：后端行 -> 前端卡片。PC 与 mobile 共用此模块。
const CATEGORY_LABEL = {pc:"电脑外设", mobile:"数码配件", audio:"音频", acc:"周边"};

function normalize(row) {
  const price = "¥" + (row.price_cents / 100).toFixed(2);
  let stockStatus;
  if (row.stock === 0) stockStatus = "out";
  else if (row.stock <= 10) stockStatus = "low";
  else stockStatus = "in";
  return {
    id: row.id,
    sku: row.sku,
    title: row.name,
    categoryLabel: CATEGORY_LABEL[row.category] || row.category,
    priceText: price,
    stock: row.stock,
    stockStatus,
  };
}
module.exports = { normalize, CATEGORY_LABEL };
