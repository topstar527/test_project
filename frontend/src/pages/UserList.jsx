import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../config/api";

export const UserList = () => {
  const [users, setUsers] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const res = await api.get("/users/");
      setUsers(res.data);
    } catch (error) {
      console.error("Failed to fetch users:", error);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm("Are you sure you want to delete this user?")) {
      try {
        await api.delete(`/users/${id}/`);
        fetchUsers();
      } catch (error) {
        console.error("Delete failed:", error);
      }
    }
  };

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Users</h1>
      <button
        className="bg-blue-500 text-white px-4 py-2 mb-4 rounded"
        onClick={() => navigate("/users/add")}
      >
        Add User
      </button>
      <div className="overflow-x-auto">
        <table className="w-full border">
          <thead>
            <tr className="bg-gray-100">
              <th className="border p-2">ID</th>
              <th className="border p-2">Email</th>
              <th className="border p-2">Name</th>
              <th className="border p-2">Username</th>
              <th className="border p-2">Company</th>
              <th className="border p-2">Roles</th>
              <th className="border p-2">Active</th>
              <th className="border p-2">Expiry</th>
              <th className="border p-2">User Type</th>
              <th className="border p-2">Customer Reference</th>
              <th className="border p-2">Actions</th>
            </tr>
          </thead>
          <tbody>
            {users.map((u) => (
              <tr key={u.id}>
                <td className="border p-2">{u.id}</td>
                <td className="border p-2">{u.email}</td>
                <td className="border p-2">
                  {u.fname} {u.lname}
                </td>
                <td className="border p-2">{u.username}</td>
                <td className="border p-2">{u.company?.name || "N/A"}</td>
                <td className="border p-2">
                  {u.roles && u.roles.length > 0
                    ? u.roles.map((role) => role.role_name).join(", ")
                    : "N/A"}
                </td>
                <td className="border p-2">{u.is_active ? "Yes" : "No"}</td>
                <td className="border p-2">{u.expiry_date || "—"}</td>
                <td className="border p-2">{u.user_type}</td>
                <td className="border p-2">{u.customer_reference}</td>
                <td className="border p-2">
                  <button
                    className="bg-yellow-500 text-white px-2 py-1 mr-2 rounded"
                    onClick={() => navigate(`/users/update/${u.id}`)}
                  >
                    Edit
                  </button>
                  <button
                    className="bg-red-500 text-white px-2 py-1 rounded"
                    onClick={() => handleDelete(u.id)}
                  >
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
