import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../config/api";

export const UserForm = ({ mode, userId }) => {
  const [user, setUser] = useState(null);
  const [companies, setCompanies] = useState([]);
  const [roles, setRoles] = useState([]);
  const formRef = useRef(null);
  const navigate = useNavigate();

  useEffect(() => {
    fetchCompanies();
    fetchRoles();
    if (mode === "edit" && userId) fetchUser(userId);
    else
      setUser({
        email: "",
        fname: "",
        lname: "",
        username: "",
        company_id: "",
        is_active: true,
        expiry_date: "",
        user_type: "EMPLOYEE",
        roles: [],
      });
  }, []);

  const fetchUser = async (id) => {
    try {
      const res = await api.get(`/users/${id}/`);
      setUser({
        ...res.data,
        expiry_date: res.data.expiry_date || "",
        roles: res.data.roles || [],
      });
    } catch (err) {
      console.error("Failed to fetch user:", err);
    }
  };

  const fetchCompanies = async () => {
    const res = await api.get("/companies/");
    setCompanies(res.data);
  };

  const fetchRoles = async () => {
    const res = await api.get("/roles/");
    setRoles(res.data);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const form = formRef.current;
    const formData = new FormData(form);

    const data = {
      email: formData.get("email"),
      fname: formData.get("fname"),
      lname: formData.get("lname"),
      username: formData.get("username"),
      company_id: Number(formData.get("company_id") || 0),
      user_type: formData.get("user_type"),
      expiry_date: formData.get("expiry_date") || null,
      is_active: formData.get("is_active") === "on",
      role_ids: Array.from(formData.getAll("roles")).map(Number),
    };
    console.log(data);
    try {
      if (mode === "edit") {
        await api.put(`/users/${userId}/`, data);
      } else {
        await api.post("/users/", data);
      }
      navigate("/users");
    } catch (err) {
      console.error("Save failed:", err);
    }
  };

  if (!user) return null;

  return (
    <form
      ref={formRef}
      onSubmit={handleSubmit}
      className="p-6 max-w-xl mx-auto bg-white rounded shadow"
    >
      <h2 className="text-xl font-bold mb-4">
        {mode === "edit" ? "Edit User" : "Add User"}
      </h2>
      <div className="space-y-4">
        <input
          name="email"
          defaultValue={user.email}
          placeholder="Email"
          type="email"
          className="w-full p-2 border rounded"
          required
        />
        <input
          name="fname"
          defaultValue={user.fname}
          placeholder="First Name"
          className="w-full p-2 border rounded"
        />
        <input
          name="lname"
          defaultValue={user.lname}
          placeholder="Last Name"
          className="w-full p-2 border rounded"
        />
        <input
          name="username"
          defaultValue={user.username}
          placeholder="Username"
          className="w-full p-2 border rounded"
        />
        <select
          name="company_id"
          defaultValue={user.company_id}
          className="w-full p-2 border rounded"
        >
          <option value="">Select Company</option>
          {companies.map((c) => (
            <option key={c.id} value={c.id}>
              {c.name}
            </option>
          ))}
        </select>
        <select
          name="user_type"
          defaultValue={user.user_type}
          className="w-full p-2 border rounded"
        >
          <option value="EMPLOYEE">Employee</option>
          <option value="CUSTOMER">Customer</option>
        </select>
        <select
          name="roles"
          multiple
          defaultValue={user.roles.map((r) => r.id)}
          className="w-full p-2 border rounded"
        >
          {roles.map((role) => (
            <option key={role.id} value={role.id}>
              {role.role_name}
            </option>
          ))}
        </select>
        <input
          name="expiry_date"
          defaultValue={user.expiry_date || ""}
          type="date"
          className="w-full p-2 border rounded"
        />
        <label className="flex items-center space-x-2">
          <input
            name="is_active"
            type="checkbox"
            defaultChecked={user.is_active}
          />
          <span>Active</span>
        </label>
      </div>
      <div className="mt-4 flex justify-end gap-2">
        <button
          type="button"
          onClick={() => navigate(-1)}
          className="bg-gray-400 text-white px-4 py-2 rounded"
        >
          Cancel
        </button>
        <button
          type="submit"
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >
          {mode === "edit" ? "Update" : "Add"}
        </button>
      </div>
    </form>
  );
};
