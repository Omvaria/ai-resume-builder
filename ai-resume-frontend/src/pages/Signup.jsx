import { useState } from "react";
import API from "../services/api";

function Signup() {

  const [form, setForm] =
    useState({
      full_name: "",
      email: "",
      password: "",
    });

  const handleChange =
    (e) => {
      setForm({
        ...form,
        [e.target.name]:
        e.target.value,
      });
    };

  const handleSubmit =
    async (e) => {

      e.preventDefault();

      try {

        const response =
          await API.post(
            "/signup",
            form
          );

        alert(
          "Signup successful!"
        );

        console.log(
          response.data
        );

      } catch (error) {

        console.log(error);

        alert(
          "Signup failed"
        );
      }
    };

  return (
    <div className="flex justify-center items-center h-screen">

      <form
        onSubmit={
          handleSubmit
        }
        className="bg-white p-8 rounded shadow-md w-96"
      >

        <h2 className="text-2xl font-bold mb-4">
          Signup
        </h2>

        <input
          type="text"
          name="full_name"
          placeholder="Full Name"
          className="border p-2 w-full mb-4"
          onChange={
            handleChange
          }
        />

        <input
          type="email"
          name="email"
          placeholder="Email"
          className="border p-2 w-full mb-4"
          onChange={
            handleChange
          }
        />

        <input
          type="password"
          name="password"
          placeholder="Password"
          className="border p-2 w-full mb-4"
          onChange={
            handleChange
          }
        />

        <button
          type="submit"
          className="bg-blue-600 text-white w-full p-2 rounded"
        >
          Signup
        </button>

      </form>
    </div>
  );
}

export default Signup;