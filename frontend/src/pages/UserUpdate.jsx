import { useParams } from "react-router-dom";
import { UserForm } from "../components/UserForm";
export const UpdateUser = () => {
  const { id } = useParams();
  return <UserForm mode="edit" userId={id} />;
};
