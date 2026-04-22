const API_BASE = window.location.hostname === "localhost"
    ? "http://localhost:8000/api"
    : "/api";

// Add a new product row to the form
function addProductRow() {
    const container = document.getElementById("products-container");
    const row = document.createElement("div");
    row.className = "product-row";
    row.innerHTML = `
    <input type="text" placeholder="Product name" class="product-name" oninput="updateTotal()" />
    <input type="number" placeholder="Price" class="product-price" min="0" step="0.01" oninput="updateTotal()" />
    <input type="number" placeholder="Qty" class="product-qty" min="1" step="1" value="1" oninput="updateTotal()" />
    <button class="btn-remove" onclick="removeRow(this)" title="Remove">×</button>
  `;
    container.appendChild(row);
    updateTotal();
}

// Remove a product row (keep at least one)
function removeRow(btn) {
    const rows = document.querySelectorAll(".product-row");
    if (rows.length === 1) {
        alert("At least one product is required.");
        return;
    }
    btn.parentElement.remove();
    updateTotal();
}

// Recalculate and display total live
function updateTotal() {
    const rows = document.querySelectorAll(".product-row");
    let total = 0;
    rows.forEach(row => {
        const price = parseFloat(row.querySelector(".product-price").value);
        const qty = parseInt(row.querySelector(".product-qty").value) || 1;
        if (!isNaN(price) && price > 0) total += price * qty;
    });
    document.getElementById("total-display").textContent = "₹ " + total.toFixed(2);
}

// Validate and submit the bill
async function submitBill() {
    const name = document.getElementById("customer_name").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const date = document.getElementById("date").value.trim();

    // Collect products
    const nameInputs = document.querySelectorAll(".product-name");
    const priceInputs = document.querySelectorAll(".product-price");
    const qtyInputs = document.querySelectorAll(".product-qty");
    const products = [];

    for (let i = 0; i < nameInputs.length; i++) {
        const pName = nameInputs[i].value.trim();
        const pPrice = parseFloat(priceInputs[i].value);
        const pQty = parseInt(qtyInputs[i].value);
        if (!pName || isNaN(pPrice) || pPrice <= 0) {
            showAlert("error", "Please fill in all product fields with valid values.");
            return;
        }
        if (isNaN(pQty) || pQty < 1) {
            showAlert("error", "Quantity must be at least 1.");
            return;
        }
        products.push({ name: pName, price: pPrice, quantity: pQty });
    }

    // Basic validation
    if (!name || !phone || !date) {
        showAlert("error", "Please fill in all customer details.");
        return;
    }

    if (!products.length) {
        showAlert("error", "Add at least one product.");
        return;
    }

    const total = products.reduce((sum, p) => sum + p.price * p.quantity, 0);

    const payload = { customer_name: name, phone, date, products, total };

    try {
        const res = await fetch(`${API_BASE}/create-bill`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await res.json();

        if (!res.ok) {
            showAlert("error", data.detail || "Something went wrong.");
            return;
        }

        showAlert("success");
        resetForm();

    } catch (err) {
        showAlert("error", "Could not connect to server. Is the backend running?");
    }
}

function showAlert(type, message = "") {
    // Hide both first
    document.getElementById("alert-success").style.display = "none";
    document.getElementById("alert-error").style.display = "none";

    if (type === "success") {
        document.getElementById("alert-success").style.display = "block";
    } else {
        const el = document.getElementById("alert-error");
        el.textContent = message;
        el.style.display = "block";
    }

    // Scroll to top to show message
    window.scrollTo({ top: 0, behavior: "smooth" });
}

function resetForm() {
    document.getElementById("customer_name").value = "";
    document.getElementById("phone").value = "";
    document.getElementById("date").valueAsDate = new Date();
    document.getElementById("products-container").innerHTML = "";
    addProductRow();
    updateTotal();
}
