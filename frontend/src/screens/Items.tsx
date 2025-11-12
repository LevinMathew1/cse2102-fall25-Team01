import { useEffect, useState } from "react";

interface Item {
  id: number;
  name: string;
  price: number;
  category?: string;
  style?: string;
  location?: string;
  description?: string;
  image_url?: string;
}

export default function Items() {
  const [items, setItems] = useState<Item[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchItems() {
      try {
        const baseUrl = (import.meta as any).env?.VITE_API_BASE_URL ?? "";
        const res = await fetch(`${baseUrl}/items/`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        setItems(data);
      } catch {
        setError("Failed to load items.");
      }
    }
    fetchItems();
  }, []);

  if (error) return <p style={{ color: "red" }}>{error}</p>;

  return (
    <div style={{ padding: "2rem" }}>
      <h2 style={{ marginBottom: "1.5rem" }}>Available Items</h2>
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fill, minmax(250px, 1fr))",
          gap: "1.5rem",
        }}
      >
        {items.map((item) => (
          <div
            key={item.id}
            style={{
              border: "1px solid #ddd",
              borderRadius: "10px",
              padding: "1rem",
              textAlign: "center",
              boxShadow: "0 2px 5px rgba(0,0,0,0.1)",
            }}
          >
            {item.image_url ? (
              <img
                src={item.image_url}
                alt={item.name}
                style={{
                  width: "50%",
                  height: "180px",
                  objectFit: "cover",
                  objectPosition: "top center",
                  borderRadius: "8px",
                  marginBottom: "1rem",
                }}
              />
            ) : (
              <div
                style={{
                  width: "100%",
                  height: "180px",
                  background: "#eee",
                  borderRadius: "8px",
                  marginBottom: "1rem",
                }}
              />
            )}
            <h3>{item.name}</h3>
            <p style={{ color: "#555" }}>${item.price}</p>
            {item.description && (
              <p style={{ fontSize: "0.9rem", color: "#666" }}>
                {item.description}
              </p>
            )}
            {item.location && (
              <p style={{ fontSize: "0.8rem", color: "#999" }}>
                📍 {item.location}
              </p>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
