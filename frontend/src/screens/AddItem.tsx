import { useState } from "react";
import axios from "axios";

export default function AddItem() {
  const [form, setForm] = useState({
    name: "",
    price: "",
    category: "",
    style: "",
    location: "",
    description: "",
    image_url: ""
  });

  const [status, setStatus] = useState("");

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatus("Adding...");

    try {
      const api = (import.meta as any).env?.VITE_API_BASE_URL || "http://127.0.0.1:5000";
      const response = await axios.post(`${api}/items/`, {
        name: form.name,
        price: parseFloat(form.price),
        category: form.category,
        style: form.style,
        location: form.location,
        description: form.description,
        image_url: form.image_url,
      });

      if (response.status === 201) {
        setStatus("Item added successfully!");
        setForm({
          name: "",
          price: "",
          category: "",
          style: "",
          location: "",
          description: "",
          image_url: ""
        });
      } else {
        setStatus("Failed to add item. Please try again.");
      }
    } catch (error) {
      console.error("Add item error:", error);
      setStatus(" Failed to add item. Check backend connection or input fields.");
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.header}>Add New Item</h2>
      <form onSubmit={handleSubmit} style={styles.form}>
        <input name="name" placeholder="Name" value={form.name} onChange={handleChange} required style={styles.input} />
        <input name="price" placeholder="Price" value={form.price} onChange={handleChange} required style={styles.input} />
        <input name="category" placeholder="Category" value={form.category} onChange={handleChange} style={styles.input} />
        <input name="style" placeholder="Style" value={form.style} onChange={handleChange} style={styles.input} />
        <input name="location" placeholder="Location" value={form.location} onChange={handleChange} style={styles.input} />
        <textarea name="description" placeholder="Description" value={form.description} onChange={handleChange} style={styles.input} />
        <input name="image_url" placeholder="Image URL" value={form.image_url} onChange={handleChange} style={styles.input} />
        <button type="submit" style={styles.button}>Add Item</button>
      </form>
      {status && <p style={styles.status}>{status}</p>}
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    padding: "2rem",
    maxWidth: "600px",
    margin: "auto",
    color: "#333",
  },
  header: {
    textAlign: "center",
    color: "#071d50ff",
  },
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "1rem",
  },
  input: {
    padding: "0.8rem",
    border: "1px solid #ccc",
    borderRadius: "8px",
  },
  textarea: {
    padding: "0.8rem",
    border: "1px solid #ccc",
    borderRadius: "8px",
    minHeight: "80px",
  },
  button: {
    backgroundColor: "#11daabff",
    color: "black",
    fontWeight: 600,
    padding: "0.8rem",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
  },
  status: {
    textAlign: "center",
    marginTop: "1rem",
  },
};
