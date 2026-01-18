$(document).ready(function() {
    let socketio_chat = io('/chat');
    let username = "";
    let room = "lobby";

    console.log("created");

    $('#username-btn-send').click(function() {
        username = $('#input-username').val();
        $('#input-username').val('');
//        socketio_chat.emit('new_message', msg);
    });

    socketio_chat.on('connect', function() {
        console.log("connected");
    });

    socketio_chat.on('new_message', function(data) {
        $('#text-area').append(`
        <div class='msg'>
            <div class="text">${data.msg}</div>
            <div class="username">${data.username}</div>
            <div class="date">${data.date}</div>
        </div>
        `)
    });

    $('#room-btn-send').click(function() {
        let new_room = $('#input-room').val();
        $('#input-room').val('');
        socketio_chat.emit('room_change', {
            'old_room': room,
            "new_room": new_room
        });
        room = new_room;
    });

    $('#btn-send').click(function() {
        let message = $('#input-msg').val();
        $('#input-msg').val('');
        socketio_chat.emit('new_message', {
            'message': message,
            "username": username,
            "room": room
        });
        socketio_chat.emit('new_message',{
            'message':message,
            "username": "ОТВЕЧАЕТ НИКИТА БУЯНОВ",
            "room": room
        })
    });

});
