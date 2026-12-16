
import { useState, useEffect } from "react";
import Auth from "./Auth";
import "./App.css";

function App() {
  const [products, setProducts] = useState([]);
  const [cart, setCart] = useState([]);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [customer, setCustomer] = useState(null);

  const [shippingAddress, setShippingAddress] = useState("");
  const [paymentMethod, setPaymentMethod] = useState("UPI");
  const [checkoutLoading, setCheckoutLoading] = useState(false);
  const [orderConfirmation, setOrderConfirmation] = useState(null);

  // Fetch products
  useEffect(() => {
    async function fetchProducts() {
      try {
        const response = await fetch("http://127.0.0.1:8000/products/");
        if (!response.ok) throw new Error("Unable to fetch products");

        const data = await response.json();
        setProducts(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchProducts();
  }, []);

  // Fetch customer cart
  useEffect(() => {
    if (!customer) return;

    async function fetchCart() {
      try {
        const response = await fetch(
          `http://127.0.0.1:8000/cart/${customer.id}`
        );

        if (!response.ok) throw new Error("Unable to fetch cart");

        const data = await response.json();
        setCart(data.items);
      } catch (err) {
        console.error("Cart loading error:", err);
      }
    }

    fetchCart();
  }, [customer]);

  // Add to cart
  async function addToCart(product) {
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/cart/${customer.id}/add`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            product_id: product.id,
            quantity: 1,
          }),
        }
      );

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Unable to add product");

      setCart(data.items);
    } catch (err) {
      alert(err.message);
    }
  }

  // Remove from cart
  async function removeFromCart(productId) {
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/cart/${customer.id}/remove/${productId}`,
        { method: "DELETE" }
      );

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Unable to remove product");

      setCart(data.items);
    } catch (err) {
      alert(err.message);
    }
  }

  // Update quantity
  async function updateCartQuantity(productId, quantity) {
    if (quantity < 1) return;

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/cart/${customer.id}/update/${productId}`,
        {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ quantity }),
        }
      );

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Unable to update quantity");

      setCart(data.items);
    } catch (err) {
      alert(err.message);
    }
  }

  // Clear cart
  async function clearCart() {
    const response = await fetch(
      `http://127.0.0.1:8000/cart/${customer.id}/clear`,
      { method: "DELETE" }
    );

    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Unable to clear cart");

    setCart([]);
  }

  // Checkout: Create order and process payment
  async function handleCheckout(event) {
    event.preventDefault();

    if (cart.length === 0) {
      alert("Your cart is empty.");
      return;
    }

    if (shippingAddress.trim().length < 10) {
      alert("Please enter a valid shipping address (at least 10 characters).");
      return;
    }

    setCheckoutLoading(true);
    setOrderConfirmation(null);

    try {
      // Step 1: Create order
      const orderResponse = await fetch("http://127.0.0.1:8000/orders/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          customer_id: customer.id,
          items: cart.map((item) => ({
            product_id: item.product_id,
            quantity: item.quantity,
          })),
          shipping_address: shippingAddress.trim(),
        }),
      });

      const orderData = await orderResponse.json();

      if (!orderResponse.ok) {
        throw new Error(orderData.detail || "Order creation failed");
      }

      // Step 2: Process payment
      const paymentResponse = await fetch(
        "http://127.0.0.1:8000/payments/process",
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            order_id: orderData.order_id,
            payment_method: paymentMethod,
          }),
        }
      );

      const paymentData = await paymentResponse.json();

      if (!paymentResponse.ok) {
        throw new Error(
          paymentData.detail ||
          `Payment failed. Your order ID is ${orderData.order_id}.`
        );
      }

      // Step 3: Clear cart after successful payment
      await clearCart();

      setOrderConfirmation({
        order: orderData,
        payment: paymentData,
      });

      setShippingAddress("");
    } catch (err) {
      alert(err.message);
    } finally {
      setCheckoutLoading(false);
    }
  }

  // Product filters
  const filteredProducts = products.filter((product) => {
    const matchesSearch = product.name
      .toLowerCase()
      .includes(search.toLowerCase());

    const matchesCategory =
      category === "All" || product.category === category;

    return matchesSearch && matchesCategory;
  });

  const categoryEmoji = {
    Electronics: "🎧",
    Fashion: "👟",
    Home: "🏠",
  };

  const cartTotal = cart.reduce(
    (total, item) => total + item.subtotal,
    0
  );

  if (!customer) {
    return <Auth onLogin={setCustomer} />;
  }

  return (
    <div className="app">
      <header className="navbar">
        <a className="logo" href="#home">
          ShopSphere<span>.</span>
        </a>

        <nav>
          <a href="#home">Home</a>
          <a href="#products">Products</a>
          <a href="#cart">Cart</a>
          <a href="#about">About</a>
        </nav>

        <div className="cart">
          Welcome, {customer.full_name} | 🛒 Cart{" "}
          <span>
            {cart.reduce((total, item) => total + item.quantity, 0)}
          </span>
        </div>
      </header>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <p className="eyebrow">YOUR EVERYDAY SHOPPING DESTINATION</p>
            <h1>Find Everything You Need, All in One Place.</h1>
            <p>
              Discover quality products, great prices and a simple
              shopping experience.
            </p>
            <a href="#products" className="shop-button">
              Explore Products →
            </a>
          </div>

          <div className="hero-visual">🛍️</div>
        </section>

        <section className="products-section" id="products">
          <div className="section-heading">
            <div>
              <p className="eyebrow">OUR COLLECTION</p>
              <h2>Featured Products</h2>
            </div>

            <input
              type="text"
              placeholder="Search products..."
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>

          <div className="categories">
            {["All", "Electronics", "Fashion", "Home"].map((item) => (
              <button
                key={item}
                className={category === item ? "active" : ""}
                onClick={() => setCategory(item)}
              >
                {item}
              </button>
            ))}
          </div>

          {loading && <p>Loading products...</p>}
          {error && <p className="empty-message">{error}</p>}

          {!loading && !error && (
            <>
              <div className="product-grid">
                {filteredProducts.map((product) => (
                  <article className="product-card" key={product.id}>
                    <div className="product-image">
                      {categoryEmoji[product.category] || "📦"}
                    </div>

                    <p className="product-category">{product.category}</p>
                    <h3>{product.name}</h3>

                    <div className="product-footer">
                      <strong>
                        ₹{Number(product.price).toLocaleString("en-IN")}
                      </strong>
                      <button onClick={() => addToCart(product)}>
                        Add to Cart
                      </button>
                    </div>
                  </article>
                ))}
              </div>

              {filteredProducts.length === 0 && (
                <p className="empty-message">No products found.</p>
              )}
            </>
          )}
        </section>

        <section className="cart-summary" id="cart">
          <h2>Your Cart</h2>

          <p>
            {cart.reduce((total, item) => total + item.quantity, 0)} item(s) added
          </p>

          {cart.map((item) => (
            <div key={item.product_id}>
              <p>
                {item.product_name} × {item.quantity}
              </p>

              <button
                onClick={() =>
                  updateCartQuantity(item.product_id, item.quantity - 1)
                }
                disabled={item.quantity <= 1}
              >
                -
              </button>

              <span> {item.quantity} </span>

              <button
                onClick={() =>
                  updateCartQuantity(item.product_id, item.quantity + 1)
                }
              >
                +
              </button>

              <button onClick={() => removeFromCart(item.product_id)}>
                Remove
              </button>
            </div>
          ))}

          <h3>Total: ₹{cartTotal.toLocaleString("en-IN")}</h3>

          <button
            onClick={clearCart}
            disabled={cart.length === 0}
          >
            Clear Cart
          </button>

          {cart.length > 0 && (
            <form className="checkout-form" onSubmit={handleCheckout}>
              <h2>Checkout</h2>

              <label htmlFor="shippingAddress">
                Shipping Address
              </label>

              <textarea
                id="shippingAddress"
                value={shippingAddress}
                onChange={(event) => setShippingAddress(event.target.value)}
                placeholder="Enter your complete delivery address"
                minLength={10}
                required
                rows={3}
              />

              <label htmlFor="paymentMethod">
                Payment Method
              </label>

              <select
                id="paymentMethod"
                value={paymentMethod}
                onChange={(event) => setPaymentMethod(event.target.value)}
              >
                <option value="UPI">UPI</option>
                <option value="Credit Card">Credit Card</option>
                <option value="Debit Card">Debit Card</option>
                <option value="Cash on Delivery">Cash on Delivery</option>
              </select>

              <button type="submit" disabled={checkoutLoading}>
                {checkoutLoading
                  ? "Processing..."
                  : `Place Order · ₹${cartTotal.toLocaleString("en-IN")}`}
              </button>
            </form>
          )}
        </section>

        {orderConfirmation && (
          <section className="order-confirmation">
            <h2>🎉 Order Placed Successfully!</h2>
            <p>
              Order ID: <strong>{orderConfirmation.order.order_id}</strong>
            </p>
            <p>
              Amount: ₹
              {Number(orderConfirmation.payment.amount).toLocaleString("en-IN")}
            </p>
            <p>
              Payment Status:{" "}
              <strong>{orderConfirmation.payment.payment_status}</strong>
            </p>
            <p>
              Transaction Reference:{" "}
              {orderConfirmation.payment.transaction_reference || "Not available"}
            </p>
            <p>
              Order Status: <strong>{orderConfirmation.order.status}</strong>
            </p>
          </section>
        )}
      </main>

      <footer id="about">
        <p>© 2026 ShopSphere. Built with React.js.</p>
      </footer>
    </div>
  );
}

export default App;



















// import { useState } from "react";
// import "./App.css";

// const products = [
//   { id: 1, name: "Wireless Headphones", category: "Electronics", price: 1999, emoji: "🎧" },
//   { id: 2, name: "Smart Watch", category: "Electronics", price: 2499, emoji: "⌚" },
//   { id: 3, name: "Running Shoes", category: "Fashion", price: 1799, emoji: "👟" },
//   { id: 4, name: "Backpack", category: "Fashion", price: 999, emoji: "🎒" },
//   { id: 5, name: "Coffee Maker", category: "Home", price: 3299, emoji: "☕" },
//   { id: 6, name: "Desk Lamp", category: "Home", price: 799, emoji: "💡" },
// ];

// function App() {
//   const [cart, setCart] = useState([]);
//   const [search, setSearch] = useState("");
//   const [category, setCategory] = useState("All");

//   function addToCart(product) {
//     setCart((currentCart) => [...currentCart, product]);
//   }

//   const filteredProducts = products.filter((product) => {
//     const matchesSearch = product.name
//       .toLowerCase()
//       .includes(search.toLowerCase());

//     const matchesCategory =
//       category === "All" || product.category === category;

//     return matchesSearch && matchesCategory;
//   });

//   return (
//     <div className="app">
//       <header className="navbar">
//         <a className="logo" href="/">ShopSphere<span>.</span></a>

//         <nav>
//           <a href="#home">Home</a>
//           <a href="#products">Products</a>
//           <a href="#about">About</a>
//         </nav>

//         <div className="cart">
//           🛒 Cart <span>{cart.length}</span>
//         </div>
//       </header>

//       <main>
//         <section className="hero" id="home">
//           <div className="hero-content">
//             <p className="eyebrow">YOUR EVERYDAY SHOPPING DESTINATION</p>
//             <h1>Find Everything You Need, All in One Place.</h1>
//             <p>
//               Discover quality products, great prices and a simple
//               shopping experience.
//             </p>
//             <a href="#products" className="shop-button">
//               Explore Products →
//             </a>
//           </div>
//           <div className="hero-visual">🛍️</div>
//         </section>

//         <section className="products-section" id="products">
//           <div className="section-heading">
//             <div>
//               <p className="eyebrow">OUR COLLECTION</p>
//               <h2>Featured Products</h2>
//             </div>

//             <input
//               type="text"
//               placeholder="Search products..."
//               value={search}
//               onChange={(event) => setSearch(event.target.value)}
//             />
//           </div>

//           <div className="categories">
//             {["All", "Electronics", "Fashion", "Home"].map((item) => (
//               <button
//                 key={item}
//                 className={category === item ? "active" : ""}
//                 onClick={() => setCategory(item)}
//               >
//                 {item}
//               </button>
//             ))}
//           </div>

//           <div className="product-grid">
//             {filteredProducts.map((product) => (
//               <article className="product-card" key={product.id}>
//                 <div className="product-image">{product.emoji}</div>
//                 <p className="product-category">{product.category}</p>
//                 <h3>{product.name}</h3>
//                 <div className="product-footer">
//                   <strong>₹{product.price.toLocaleString("en-IN")}</strong>
//                   <button onClick={() => addToCart(product)}>
//                     Add to Cart
//                   </button>
//                 </div>
//               </article>
//             ))}
//           </div>

//           {filteredProducts.length === 0 && (
//             <p className="empty-message">No products found.</p>
//           )}
//         </section>

//         <section className="cart-summary">
//           <h2>Your Cart</h2>
//           <p>{cart.length} item(s) added</p>
//           <strong>
//             Total: ₹{cart.reduce((total, item) => total + item.price, 0).toLocaleString("en-IN")}
//           </strong>
//         </section>
//       </main>

//       <footer id="about">
//         <p>© 2026 ShopSphere. Built with React.js.</p>
//       </footer>
//     </div>
//   );
// }

// export default App;
