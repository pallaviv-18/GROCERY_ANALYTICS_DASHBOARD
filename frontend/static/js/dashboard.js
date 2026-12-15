async function getJSON(url){const r=await fetch(url);if(!r.ok)throw new Error("API error: "+url);return r.json()}
function money(v){return new Intl.NumberFormat("en-IN",{style:"currency",currency:"INR",maximumFractionDigits:0}).format(v||0)}
function chart(id,type,labels,data,label){new Chart(document.getElementById(id),{type,data:{labels,datasets:[{label,data,backgroundColor:type==="line"?"rgba(49,139,99,.16)":["#3c8c69","#79b995","#b8d9c4","#e6bd70","#85a9bd","#c5a2ce"],borderColor:"#398563",borderWidth:2,fill:type==="line",tension:.3}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:type==="pie"}}}})}
async function init(){try{
 const d=await getJSON("/api/dashboard"),t=d.totals;
 document.getElementById("revenue").textContent=money(t.revenue);document.getElementById("units").textContent=Number(t.units||0).toLocaleString("en-IN");document.getElementById("transactions").textContent=Number(t.transactions||0).toLocaleString("en-IN");document.getElementById("products").textContent=t.products||0;
 const [daily,cats,top,stock,insights,transactions]=await Promise.all([
   getJSON("/api/daily-sales"),getJSON("/api/categories"),getJSON("/api/top-products"),
   getJSON("/api/inventory"),getJSON("/api/insights"),getJSON("/api/transactions")
 ]);
 chart("dailyChart","line",daily.map(x=>x.date),daily.map(x=>x.revenue),"Revenue");
 chart("categoryChart","pie",cats.map(x=>x.name),cats.map(x=>x.revenue),"Revenue");
 chart("topChart","bar",top.map(x=>x.name),top.map(x=>x.quantity),"Units sold");
 chart("stockChart","bar",stock.map(x=>x.name),stock.map(x=>x.stock),"Stock");
 const insightCards=[
   ["Leading category",insights.top_category.name,money(insights.top_category.value)],
   ["Top product",insights.top_product.name,insights.top_product.value+" units"],
   ["Peak sales day",insights.peak_day.name,money(insights.peak_day.value)],
   ["Quantity outliers",String(insights.outliers.value),"flagged for review"]
 ];
 document.getElementById("insights").innerHTML=insightCards.map(([title,name,detail])=>`<article><p>${title}</p><h3>${name}</h3><small>${detail}</small></article>`).join("");
 document.getElementById("transactionsTable").innerHTML=transactions.map(row=>`<tr><td>${row.Date}</td><td>${row.Product_Name}</td><td>${row.Category}</td><td>${row.Quantity}</td><td>${money(row.Unit_Price)}</td><td>${money(row.Total_Sales)}</td></tr>`).join("");
}catch(e){console.error(e);document.querySelector(".live").textContent="● Could not load data";}}
init();
