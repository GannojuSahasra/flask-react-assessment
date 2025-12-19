import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:5000/api';

export interface Comment {
  id: string;
  task_id: string;
  content: string;
}

export const CommentsService = {
  // Add a comment for a task
  addComment: async (taskId: string, content: string): Promise<Comment> => {
    const response = await axios.post(
      `${API_BASE_URL}/tasks/${taskId}/comments`,
      { content }
    );
    return response.data;
  },

  // Delete a comment by id
  deleteComment: async (commentId: string): Promise<void> => {
    await axios.delete(`${API_BASE_URL}/comments/${commentId}`);
  },
};