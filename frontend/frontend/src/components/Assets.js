// Assets.js
import React, { useState, useEffect } from "react";
import axios from "axios";

function Assets() {
  const [assets, setAssets] = useState([]);
  const [users, setUsers] = useState([]);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [ownerId, setOwnerId] = useState("");
  const [beneficiaryId, setBeneficiaryId] = useState(""); // optional beneficiary

  useEffect(() => {
    fetchAssets();
    fetchUsers();
  }, []);

  // Fetch all assets
  const fetchAssets = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/assets");
      setAssets(res.data);
    } catch (err) {
      console.error("Error fetching assets:", err);
      alert("Failed to fetch assets. Check backend!");
    }
  };

  // Fetch all users
  const fetchUsers = async () => {
    try {
      const res = await axios.get("http://127.0.0.1:8000/users");
      setUsers(res.data);
      if (res.data.length > 0) {
        setOwnerId(res.data[0].id); // default first user as owner
        setBeneficiaryId(""); // no default for beneficiary
      }
    } catch (err) {
      console.error("Error fetching users:", err);
      alert("Failed to fetch users. Check backend!");
    }
  };

  // Add a new asset
  const addAsset = async () => {
    if (!title || !ownerId) {
      alert("Title and Owner are required!");
      return;
    }

    try {
      const res = await axios.post("http://127.0.0.1:8000/assets", {
        title,
        description,
        owner_id: parseInt(ownerId),
        beneficiary_id: beneficiaryId ? parseInt(beneficiaryId) : null,
      });

      setAssets([...assets, res.data]);
      setTitle("");
      setDescription("");
      setBeneficiaryId("");
    } catch (err) {
      console.error("Error adding asset:", err.response?.data || err);
      alert(
        "Failed to add asset. Check backend! Make sure owner and beneficiary IDs exist."
      );
    }
  };

  // Delete asset
  const deleteAsset = async (id) => {
    if (!window.confirm("Are you sure you want to delete this asset?")) return;
    try {
      await axios.delete(`http://127.0.0.1:8000/assets/${id}`);
      setAssets(assets.filter((a) => a.id !== id));
    } catch (err) {
      console.error("Error deleting asset:", err.response?.data || err);
      alert("Failed to delete asset!");
    }
  };

  return (
    <div>
      <h2>Assets</h2>

      <div style={{ marginBottom: "10px" }}>
        <input
          type="text"
          placeholder="Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <input
          type="text"
          placeholder="Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <select value={ownerId} onChange={(e) => setOwnerId(e.target.value)}>
          {users.map((user) => (
            <option key={user.id} value={user.id}>
              {user.name} (ID: {user.id})
            </option>
          ))}
        </select>
        <select
          value={beneficiaryId}
          onChange={(e) => setBeneficiaryId(e.target.value)}
        >
          <option value="">No Beneficiary</option>
          {users.map((user) => (
            <option key={user.id} value={user.id}>
              {user.name} (ID: {user.id})
            </option>
          ))}
        </select>
        <button onClick={addAsset}>Add Asset</button>
      </div>

      <ul>
        {assets.map((a) => (
          <li key={a.id}>
            <strong>{a.title}</strong> - Owner: {a.owner_name}{" "}
            {a.beneficiary_name ? `| Beneficiary: ${a.beneficiary_name}` : ""}
            <button
              style={{ marginLeft: "10px" }}
              onClick={() => deleteAsset(a.id)}
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Assets;
