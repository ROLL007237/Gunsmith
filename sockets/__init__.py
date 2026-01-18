from flask_socketio import SocketIO, emit, Namespace, send, join_room, leave_room
from datetime import datetime

socketio = SocketIO(manage_session=False) # disable its own session!


class ChatSocket(Namespace):
	def on_connect(self):
		print("connected")
		join_room("lobby")

	def on_new_message(self, data):
		room = data.get("room")
		message = data.get("message")
		username = data.get("username")
		print(f'we have received a welcome message: {message}')
		body = {'msg': message, 'date': str(datetime.now()), 'username': username}
		emit('new_message', body, to=room)

	def on_room_change(self, data):
		leave_room(data.get("old_room"))
		join_room(data.get("new_room"))

	def on_disconnect(self):
		print("disconnected")



socketio.on_namespace(ChatSocket('/chat'))

