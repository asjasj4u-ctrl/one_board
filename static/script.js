let priceTable = document.getElementById('priceTable');
let undoStack = [];
let redoStack = [];
let messages = [];
let currentMsgIndex = 0;

// ===================== جدول الأسعار =====================
function handlePriceChange(input) {
    const row = input.closest('tr');
    const productId = row.getAttribute('data-product-id');
    const storeId = input.getAttribute('data-store-id');
    const oldValue = input.getAttribute('data-old') || '';
    undoStack.push({productId, storeId, oldValue});
    redoStack = [];
    input.setAttribute('data-old', input.value);
    generateMessages();
}

document.getElementById('saveBtn').addEventListener('click', () => {
    const rows = priceTable.querySelectorAll('tbody tr');
    rows.forEach(row => {
        const productId = row.getAttribute('data-product-id');
        row.querySelectorAll('.price-cell').forEach(cell => {
            const storeId = cell.getAttribute('data-store-id');
            const price = cell.value;
            fetch('/update_price', {
                method: 'POST',
                headers: {'Content-Type':'application/json'},
                body: JSON.stringify({product_id:productId, store_id:storeId, price})
            });
        });
    });
    alert('تم حفظ الأسعار!');
});

document.getElementById('undoBtn').addEventListener('click', () => {
    if(!undoStack.length) return;
    const last = undoStack.pop();
    const row = priceTable.querySelector(`tr[data-product-id='${last.productId}']`);
    const cell = row.querySelector(`input[data-store-id='${last.storeId}']`);
    redoStack.push({productId:last.productId, storeId:last.storeId, oldValue:cell.value});
    cell.value = last.oldValue;
    generateMessages();
});

document.getElementById('redoBtn').addEventListener('click', () => {
    if(!redoStack.length) return;
    const last = redoStack.pop();
    const row = priceTable.querySelector(`tr[data-product-id='${last.productId}']`);
    const cell = row.querySelector(`input[data-store-id='${last.storeId}']`);
    undoStack.push({productId:last.productId, storeId:last.storeId, oldValue:cell.value});
    cell.value = last.oldValue;
    generateMessages();
});

// ===================== الرسائل التسويقية =====================
function generateMessages() {
    const rows = priceTable.querySelectorAll('tbody tr');
    messages = [];
    
    rows.forEach(row=>{
        const product = row.cells[0].textContent;
        let cells = Array.from(row.querySelectorAll('.price-cell'));
        let pricesArr = cells.map(c=>parseFloat(c.value)||Infinity);
        const minPrice = Math.min(...pricesArr);
        
        // إزالة التلوين القديم
        cells.forEach(c => c.style.backgroundColor = '');
        
        // تلوين السعر الأقل إذا موجود
        if(minPrice!==Infinity){
            cells.forEach(c=>{
                if(parseFloat(c.value) === minPrice){
                    c.style.backgroundColor = '#a2f5a2'; // أخضر فاتح
                }
            });
            messages.push(`${product} بسعر ${minPrice}`);
        }
    });
    
    // تقسيم الرسائل لكل 10 منتجات
    const groupedMessages = [];
    for(let i=0; i<messages.length; i+=10){
        groupedMessages.push(messages.slice(i, i+10).join('\n'));
    }
    messages = groupedMessages;
    currentMsgIndex = 0;
    showMessage();
}

function showMessage(){
    const box = document.getElementById('messageBox');
    box.textContent = messages.length ? messages[currentMsgIndex] : 'لا توجد منتجات بأسعار مسجلة';
}

document.getElementById('prevMsg').addEventListener('click', ()=>{
    if(currentMsgIndex>0){ currentMsgIndex--; showMessage(); }
});
document.getElementById('nextMsg').addEventListener('click', ()=>{
    if(currentMsgIndex<messages.length-1){ currentMsgIndex++; showMessage(); }
});
document.getElementById('copyMsg').addEventListener('click', ()=>{
    const box = document.getElementById('messageBox');
    navigator.clipboard.writeText(box.textContent);
    alert('تم نسخ الرسالة!');
});

document.addEventListener('DOMContentLoaded', ()=>{
    priceTable.querySelectorAll('.price-cell').forEach(cell=>{
        cell.setAttribute('data-old', cell.value);
        cell.addEventListener('change', ()=>handlePriceChange(cell));
    });
    generateMessages();
});

// ===================== لوحة الإدارة =====================
function adminAction(action, data){
    fetch('/admin_action',{
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify({action, ...data})
    }).then(res=>res.json()).then(()=>location.reload());
}

// إدارة المتاجر
document.getElementById('addStoreBtn').addEventListener('click', ()=>{
    const name = document.getElementById('newStoreName').value;
    if(name) adminAction('add_store',{name});
});
document.getElementById('editStoreBtn').addEventListener('click', ()=>{
    const select = document.getElementById('storeSelect');
    const store_id = select.value;
    const name = document.getElementById('newStoreName').value;
    if(store_id && name) adminAction('edit_store',{store_id,name});
});
document.getElementById('deleteStoreBtn').addEventListener('click', ()=>{
    const store_id = document.getElementById('storeSelect').value;
    if(store_id) adminAction('delete_store',{store_id});
});

// إدارة المنتجات
document.getElementById('addProductBtn').addEventListener('click', ()=>{
    const name = document.getElementById('newProductName').value;
    const price = document.getElementById('newProductPrice').value;
    if(name && price) adminAction('add_product',{name, base_price:price});
});
document.getElementById('editProductBtn').addEventListener('click', ()=>{
    const product_id = document.getElementById('productSelect').value;
    const name = document.getElementById('newProductName').value;
    const price = document.getElementById('newProductPrice').value;
    if(product_id && name && price) adminAction('edit_product',{product_id,name,base_price:price});
});
document.getElementById('deleteProductBtn').addEventListener('click', ()=>{
    const product_id = document.getElementById('productSelect').value;
    if(product_id) adminAction('delete_product',{product_id});
});
