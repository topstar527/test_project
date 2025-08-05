import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { UserList } from "./pages/UserList";
import { AddUser } from "./pages/UserAdd";
import { UpdateUser } from "./pages/UserUpdate";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/users">
          <Route index element={<UserList />} />
          <Route path="add" element={<AddUser />} />
          <Route path="update/:id" element={<UpdateUser />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
