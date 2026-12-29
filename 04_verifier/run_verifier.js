// run_verifier.js — 离线运行时：加载目标 adapters 并跑断言。
// 用法: node run_verifier.js <target_dir>   例: node run_verifier.js 02_starter/app
const path = require("path");
const fs = require("fs");
const target = process.argv[2] || "03_reference/app";

let normalize, layout;
try {
  ({ normalize } = require(path.resolve(target, "adapters/normalize.js")));
  ({ ...layout } = require(path.resolve(target, "adapters/layout.js")));
} catch (e) {
  console.log("LOAD_FAIL " + e.message);
  process.exit(2);
}

let passed = 0, failed = 0;
const fails = [];
function check(id, cond, msg) {
  if (cond) { passed++; console.log("PASS " + id + " " + msg); }
  else { failed++; fails.push(id); console.log("FAIL " + id + " " + msg); }
}

// 构造模拟后端行（与 FastAPI 种子一致的子集）
const rows = [
  { id:1, sku:"A-1001", name:"机械键盘 K87", category:"pc",     price_cents:39900, stock:42, active:true },
  { id:2, sku:"A-1002", name:"鼠标 G304",    category:"pc",     price_cents:15900, stock:0,  active:true },
  { id:4, sku:"B-2001", name:"手机支架",      category:"mobile", price_cents:2990,  stock:150, active:true },
  { id:5, sku:"B-2002", name:"充电宝 20000", category:"mobile", price_cents:8900,  stock:23, active:true },
  { id:8, sku:"C-3002", name:"音响 Mini",    category:"audio",   price_cents:21900, stock:5,  active:true },
  { id:10,sku:"D-4001", name:"集线器 7口",   category:"acc",     price_cents:6900,  stock:60, active:true },
];

// V01-V04 归一：价格分->元、stock 状态、分类 label、标题
const n1 = normalize(rows[0]);
check("V01", n1.priceText === "¥399.00", "price cents->yuan got=" + n1.priceText);
check("V02", n1.stockStatus === "in", "stock 42 -> in got=" + n1.stockStatus);
const n2 = normalize(rows[1]);
check("V03", n2.stockStatus === "out", "stock 0 -> out got=" + n2.stockStatus);
const n5 = normalize(rows[4]);
check("V04", n5.stockStatus === "low", "stock 5 -> low got=" + n5.stockStatus);
check("V05", n1.categoryLabel === "电脑外设", "category label got=" + n1.categoryLabel);
check("V06", n1.title === "机械键盘 K87", "title passthrough");

// V07-V09 布局列数
check("V07", layout.columnsFor("mobile") === 2, "mobile cols=2 got=" + layout.columnsFor("mobile"));
check("V08", layout.columnsFor("pc") === 4, "pc cols=4 got=" + layout.columnsFor("pc"));
check("V09", layout.columnsFor("tablet") === 3, "tablet cols=3 got=" + layout.columnsFor("tablet"));

// V10-V14 mobile 分页：自洽性（不同正确实现可有不同 page size）
const msize = layout.mobilePageSize();
const mpages = layout.totalPages(rows, "mobile");
check("V10", mpages === Math.ceil(rows.length / msize),
      "mobile totalPages=" + mpages + " == ceil(" + rows.length + "/" + msize + ")");
const p1 = layout.paginate(rows, "mobile", 1);
check("V11", p1.length === msize && p1[0].id === rows[0].id,
      "page1 len=msize(" + msize + ") first=rows[0] got len=" + p1.length + " first=" + (p1[0]&&p1[0].id));
const p2 = layout.paginate(rows, "mobile", 2);
check("V12", p2.length === rows.length - msize && p2[0].id === rows[msize].id,
      "page2 len=" + (rows.length - msize) + " first=rows[msize] got len=" + p2.length + " first=" + (p2[0]&&p2[0].id));
// 拼接两页 == 原数组（无重叠无遗漏）
const joined = p1.concat(p2).map(r => r.id).join(",");
check("V13", joined === rows.map(r => r.id).join(","), "page1+page2 == rows got=" + joined);

// V14 PC 不分页：全量
check("V14", layout.paginate(rows, "pc", 1).length === rows.length,
      "pc page=all(" + rows.length + ") got=" + layout.paginate(rows, "pc", 1).length);

console.log("== " + target + " : " + passed + " passed / " + failed + " failed ==");
if (failed > 0) { console.log("FAILS " + fails.join(",")); process.exit(1); }
process.exit(0);
