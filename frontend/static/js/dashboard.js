let transactionRows=[];
async function getJSON(url){const r=await fetch(url,{cache:"no-store"});if(!r.ok)throw new Error("API error: "+url);return r.json()}
function money(v){return new Intl.NumberFormat("en-IN",{style:"currency",currency:"INR",maximumFractionDigits:0}).format(v||0)}
function chart(id,type,labels,data,label){
 const canvas=document.getElementById(id);
 if(Chart.getChart(canvas))Chart.getChart(canvas).destroy();
 new Chart(canvas,{type,data:{labels,datasets:[{label,data,backgroundColor:type==="line"?"rgba(47,127,95,.15)":(type==="pie"?["#2f7f5f","#63a780","#98c6a8","#e6bd70","#85a9bd","#c5a2ce","#ddb8a2","#9ea7d2"]:["#2f7f5f","#63a780","#98c6a8","#c7dcbf","#85a9bd","#b4a0c5"]),borderColor:"#2f7f5f",borderWidth:type==="pie"?2:0,fill:type==="line",tension:.35,borderRadius:type==="bar"?6:0}]},options:{responsive:true,maintainAspectRatio:false,scales:type==="pie"?{}:{x:{grid:{display:false}},y:{beginAtZero:true,grid:{color:"#edf2ef"}}},plugins:{legend:{display:type==="pie",position:"bottom"},tooltip:{backgroundColor:"#173d32",padding:12}}}});
}
function renderTransactions(rows){
 document.getElementById("transactionsTable").innerHTML=rows.length?rows.map(row=>`<tr><td>${row.Date}</td><td><strong>${row.Product_Name}</strong></td><td><span class="tag">${row.Category}</span></td><td>${row.Quantity}</td><td>${money(row.Unit_Price)}</td><td><strong>${money(row.Total_Sales)}</strong></td></tr>`).join(""):`<tr><td colspan="6" class="empty">No matching transactions</td></tr>`;
}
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
 transactionRows=transactions;renderTransactions(transactions);
 document.querySelector(".live").textContent="● Data connected";
}catch(e){console.error(e);document.querySelector(".live").textContent="● Could not load data";}}
init();

document.querySelectorAll("[data-scroll]").forEach(button=>button.addEventListener("click",()=>{
 document.querySelectorAll(".nav").forEach(nav=>nav.classList.remove("active"));
 if(button.classList.contains("nav"))button.classList.add("active");
 const target=document.getElementById(button.dataset.scroll);
 if(target)target.scrollIntoView({behavior:"smooth",block:"start"});
}));
document.getElementById("refreshButton").addEventListener("click",()=>{
 const button=document.getElementById("refreshButton");button.disabled=true;button.textContent="↻ Refreshing";
 init().finally(()=>{button.disabled=false;button.textContent="↻ Refresh"});
});
document.getElementById("tableSearch").addEventListener("input",event=>{
 const term=event.target.value.toLowerCase();
 renderTransactions(transactionRows.filter(row=>Object.values(row).some(value=>String(value).toLowerCase().includes(term))));
});
document.getElementById("exportButton").addEventListener("click",()=>{
 if(!transactionRows.length)return;
 const headers=["Date","Product_Name","Category","Quantity","Unit_Price","Total_Sales"];
 const csv=[headers.join(","),...transactionRows.map(row=>headers.map(header=>`"${String(row[header]??"").replaceAll('"','""')}"`).join(","))].join("\n");
 const link=document.createElement("a");link.href=URL.createObjectURL(new Blob([csv],{type:"text/csv"}));link.download="grocery_transactions.csv";link.click();URL.revokeObjectURL(link.href);
});
