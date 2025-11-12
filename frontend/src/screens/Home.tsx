import type { CSSProperties } from "react";

export default function Home() {
  return (
    <div style={styles.container}>
      <h1>Welcome to Marketplace</h1>
      <p>Browse items, message sellers, and shop safely.</p>
    </div>
  );
}

const styles: { container: CSSProperties } = {
  container: {
    textAlign: "center",
    marginTop: "100px",
  },
};
