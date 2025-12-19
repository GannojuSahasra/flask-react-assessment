import React, { useState } from "react";

const CommentsPage = () => {
  const [content, setContent] = useState("");
  const [response, setResponse] = useState<any>(null);

  const addComment = async () => {
    const res = await fetch("/api/tasks/task-1/comments", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ content }),
    });

    const data = await res.json();
    setResponse(data);
    console.log("API response:", data);
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>Add Comment</h2>

      <input
        type="text"
        placeholder="Enter comment"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        style={{ width: "300px", padding: "8px" }}
      />

      <br /><br />

      <button onClick={addComment}>Add Comment</button>

      {response && (
        <>
          <h4>Response:</h4>
          <pre>{JSON.stringify(response, null, 2)}</pre>
        </>
      )}
    </div>
  );
};

export default CommentsPage;
