import React, { useState, useEffect } from "react";
import axios from "axios";

function Users() {
  const [users, setUsers] = useState([]);
  const [name, setName] = useState("");
  const [editId, setEditId] = useState(null);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    const res = await axios.get("http://127.0.0.1:8000/users");
    setUsers(res.data);
  };

  const addOrUpdateUser = async () => {
    if (!name) return alert("Name required!");

    try {
      if (editId) {
        await axios.put(`http://127.0.0.1:8000/users/${editId}`, { name });
        setEditId(null);
      } else {
        await axios.post("http://127.0.0.1:8000/users", { name });
      }
      setName("");
      fetchUsers();
    } catch (err) {
      console.error(err.response?.data || err);
      alert("Failed to add/update user!");
    }
  };

  const editUser = (user) => {
    setName(user.name);
    setEditId(user.id);
  };

  const deleteUser = async (id) => {
    try {
      await axios.delete(`http://127.0.0.1:8000/users/${id}`);
      fetchUsers();
    } catch (err) {
      console.error(err);
      alert("Failed to delete user!");
    }
  };

  return (
    <div>
      <h2>Users</h2>
      <input
        type="text"
        placeholder="Name"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <button onClick={addOrUpdateUser}>{editId ? "Update" : "Add"} User</button>

      <ul>
        {users.map((u) => (
          <li key={u.id}>
            {u.name} (ID: {u.id})
            <button onClick={() => editUser(u)}>Edit</button>
            <button onClick={() => deleteUser(u.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default Users;
