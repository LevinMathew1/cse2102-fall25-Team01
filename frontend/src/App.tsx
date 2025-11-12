import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import Home from "./screens/Home";
import Items from "./screens/Items";
import AddItem from "./screens/AddItem"; // ✅ import added

export default function App() {
  return (
    <Router>
      <nav style={styles.navbar}>
        <h2 style={styles.logo}>Marketplace</h2>
        <div>
          <Link to="/" style={styles.link}>Home</Link>
          <Link to="/items" style={styles.link}>Items</Link>
          <Link to="/add-item" style={styles.link}>Add Item</Link>
        </div>
      </nav>

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/items" element={<Items />} />
        <Route path="/add-item" element={<AddItem />} />
      </Routes>
    </Router>
  );
}

const styles = {
  navbar: {
    backgroundColor: "#000000ff",
    color: "#11daabff",
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    padding: "1rem 2rem",
  },
  logo: { margin: 0 },
  link: {
    color: "#11daabff",
    marginLeft: "1.5rem",
    textDecoration: "none",
    fontWeight: "600",
  },
};
