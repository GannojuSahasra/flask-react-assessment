import React, { useState } from 'react';
import { CommentsService, Comment } from 'frontend/services/comments.service';

export default function CommentsPage(): React.ReactElement {
  const [taskId] = useState('task-1'); // fixed task for demo
  const [content, setContent] = useState('');
  const [comments, setComments] = useState<Comment[]>([]);
  const [error, setError] = useState<string | null>(null);

  const handleAddComment = async () => {
    try {
      setError(null);
      const newComment = await CommentsService.addComment(taskId, content);
      setComments([...comments, newComment]);
      setContent('');
    } catch (err) {
      setError('Failed to add comment');
    }
  };

  const handleDeleteComment = async (commentId: string) => {
    try {
      await CommentsService.deleteComment(commentId);
      setComments(comments.filter(c => c.id !== commentId));
    } catch (err) {
      setError('Failed to delete comment');
    }
  };

  return (
//     <div style={{ padding: '40px', maxWidth: '600px' }}>
//       <h2>Comments</h2>

//       <textarea
//         placeholder="Write a comment..."
//         value={content}
//         onChange={(e) => setContent(e.target.value)}
//         style={{ width: '100%', height: '80px' }}
//       />

//       <br /><br />

//       <button onClick={handleAddComment}>Add Comment</button>

//       {error && <p style={{ color: 'red' }}>{error}</p>}

//       <hr />

//       <ul>
//         {comments.map(comment => (
//           <li key={comment.id}>
//             {comment.content}
//             <button
//               style={{ marginLeft: '10px' }}
//               onClick={() => handleDeleteComment(comment.id)}
//             >
//               Delete
//             </button>
//           </li>
//         ))}
//       </ul>
//     </div>
//   );
<div className = "comments-container">
    <h2 className = "comments-title"> Comments </h2>
    <div className = "comment-input">
        <textarea
            placeholder = "Write the comment here..."
            value = {content}
            onChange = {(e) => setContent(e.target.value)}
        />
        <button onClick = {handleAddComment}>Add Comment</button>
    </div>

    {error && <p className = "error-test">{error}</p>}

    <div className = "comment-list">
        {comments.length == 0 && (
            <p className = "empty-text">No comments yet.</p>
        )}

        {comments.map(comment => (
            <div key = {comment.id} className = "comment-card">
                <span className="comment-text">{comment.content}</span>

                <button
                    className = "delete-btn"
                    onClick = {() => handleDeleteComment(comment.id)}
                >
                    Delete
                </button>
            </div>
        ))}
    </div>
</div>
  )};
