import React from "react";
import Users from "./components/Users";
import Assets from "./components/Assets";

function App() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Digital Will & Assets Handover System</h1>
      <Users />
      <Assets />
    </div>
  );
}

export default App;

