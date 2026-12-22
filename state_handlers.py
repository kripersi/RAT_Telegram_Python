from commands import *
from aiogram import Bot
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import *
from utils import send_safe_message, send_safe_document, send_file_and_cleanup, send_screenshot_with_caption
import asyncio


async def handle_states(message: Message, bot: Bot, state: FSMContext, command: str):
    """Handles all state machines"""
    chat_id = message.chat.id
    current_state = await state.get_state()

    # MoveMouseCoord
    if current_state == MoveMouseCoord.waiting_for_coords.state:
        await state.clear()
        parts = command.split()
        if len(parts) == 2:
            try:
                x, y = int(parts[0]), int(parts[1])
                response = await asyncio.to_thread(move_mouse_coord, x, y)
            except:
                response = '❌ Enter two numbers: x and y'
        else:
            response = '❌ Enter coordinates separated by space: x y'
        await send_safe_message(bot, chat_id, response)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after mouse movement")
        return True

    # MoveMouseDirection
    elif current_state == MoveMouseDirection.waiting_for_direction.state:
        direction = command.lower()
        if direction in ['left', 'right', 'up', 'down']:
            await state.update_data(direction=direction)
            await state.set_state(MoveMouseDirection.waiting_for_offset)
            await send_safe_message(bot, chat_id, f'📏 By how many pixels {direction}?')
        else:
            await state.clear()
            await send_safe_message(bot, chat_id, '❌ Direction must be: left, right, up, down')
        return True

    elif current_state == MoveMouseDirection.waiting_for_offset.state:
        data = await state.get_data()
        direction = data.get('direction')
        await state.clear()
        try:
            offset = int(command)
            result = await asyncio.to_thread(move_mouse_direction, direction, offset)
            response = result if result else f'❌ Movement error'
        except:
            response = '❌ Enter a number'
        await send_safe_message(bot, chat_id, response)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after mouse movement")
        return True

    # MsgBox
    elif current_state == MsgBox.waiting_for_text.state:
        await state.clear()
        response = await asyncio.to_thread(msg_box, command)
        await send_safe_message(bot, chat_id, response)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after message box")
        return True

    # MessageWrite
    elif current_state == MessageWrite.waiting_for_text.state:
        await state.clear()
        response = await asyncio.to_thread(message_write, command)
        await send_safe_message(bot, chat_id, response)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after text input")
        return True

    # CmdExec
    elif current_state == CmdExec.waiting_for_command.state:
        await state.clear()
        result = await asyncio.to_thread(execute_cmd, command)
        temp_path = os.path.join(LOG_DIR, 'cmd_output.txt')
        with open(temp_path, 'w', encoding='utf-8') as f:
            f.write(result)
        await send_file_and_cleanup(bot, chat_id, temp_path)
        await send_safe_message(bot, chat_id, result[:700])
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after CMD execution")
        return True

    # PythonExec
    elif current_state == PythonExec.waiting_for_code.state:
        await state.clear()
        path, result = await asyncio.to_thread(python_exec, command)
        if path:
            await send_file_and_cleanup(bot, chat_id, path)
        else:
            await send_safe_message(bot, chat_id, result)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after Python execution")
        return True

    # VideoPc
    elif current_state == VideoPc.waiting_for_seconds.state:
        await state.clear()
        try:
            seconds = min(int(command), 500)
            path, response = await asyncio.to_thread(record_screen, seconds)
            await send_file_and_cleanup(bot, chat_id, path)
        except:
            response = '❌ Enter number of seconds'
        await send_safe_message(bot, chat_id, response)
        return True

    # Download
    elif current_state == Download.waiting_for_path.state:
        await state.clear()
        file_path = download_file(command)
        if file_path:
            await send_safe_document(bot, chat_id, file_path)
        else:
            await send_safe_message(bot, chat_id, f'❌ File not found: {command}')
        return True

    # ClipboardSet
    elif current_state == ClipboardSet.waiting_for_text.state:
        await state.clear()
        ok, response = set_clipboard_text(command)
        await send_safe_message(bot, chat_id, response)
        return True

    # KillProcess
    elif current_state == KillProcess.waiting_for_pid.state:
        await state.clear()
        try:
            pid = int(command)
            response = kill_process_by_pid(pid)
        except ValueError:
            response = '❌ Enter a number (PID)'
        except Exception as e:
            response = f'❌ Error: {e}'
        await send_safe_message(bot, chat_id, response)
        return True

    # MicRecord
    elif current_state == MicRecord.waiting_for_seconds.state:
        await state.clear()
        try:
            seconds = min(int(command), 300)  # maximum 5 minutes
            path, response = record_audio(seconds)
            if path:
                await send_safe_document(bot, chat_id, path)
                os.remove(path)
            else:
                await send_safe_message(bot, chat_id, response)
        except:
            await send_safe_message(bot, chat_id, '❌ Enter number of seconds')
        return True

    # Run
    elif current_state == Run.waiting_for_path.state:
        await state.clear()
        response = run_file(command)
        await send_safe_message(bot, chat_id, response)
        return True

    # Wallpaper
    elif current_state == Wallpaper.waiting_for_path.state:
        await state.clear()
        response = set_wallpaper(command)
        await send_safe_message(bot, chat_id, response)
        return True

    # Ls
    elif current_state == Ls.waiting_for_path.state:
        await state.clear()
        if command.lower() == 'enter' or command == '':
            path = os.getcwd()
        else:
            path = command
        response = list_directory(path)
        await send_safe_message(bot, chat_id, response[:4000])
        return True

    # OpenBrowser
    elif current_state == OpenBrowser.waiting_for_url.state:
        await state.clear()
        response = await asyncio.to_thread(open_browser, command if command else None)
        await send_safe_message(bot, chat_id, response)
        await send_screenshot_with_caption(bot, chat_id, "📸 Screen after opening browser")
        return True

    # CreateMoreFolders
    elif current_state == CreateMoreFolders.waiting_for_count.state:
        try:
            count = int(command)
            await state.update_data(count=count)
            await state.set_state(CreateMoreFolders.waiting_for_name)
            await send_safe_message(bot, chat_id, '📁 Enter base name for folders:')
        except:
            await state.clear()
            await send_safe_message(bot, chat_id, '❌ Enter a number')
        return True

    elif current_state == CreateMoreFolders.waiting_for_name.state:
        await state.update_data(name=command)
        await state.set_state(CreateMoreFolders.waiting_for_text)
        await send_safe_message(bot, chat_id, '📝 Enter text to fill files with:')
        return True

    elif current_state == CreateMoreFolders.waiting_for_text.state:
        data = await state.get_data()
        await state.clear()
        response = create_desktop_folders(data['count'], data['name'], command)
        await send_safe_message(bot, chat_id, response)
        return True

    # DownloadFile
    elif current_state == DownloadFile.waiting_for_file.state:
        await state.clear()
        await send_safe_message(bot, chat_id, '❌ Send a file, not text')
        return True

    # WebcamRecord
    elif current_state == WebcamRecord.waiting_for_seconds.state:
        await state.clear()
        try:
            seconds = min(int(command), 60)
            path, response = record_webcam(seconds)
            if path:
                await send_safe_document(bot, chat_id, path)
                os.remove(path)
            else:
                await send_safe_message(bot, chat_id, response)
        except:
            await send_safe_message(bot, chat_id, '❌ Enter number of seconds')
        return True

    # ClickImage
    elif current_state == ClickImage.waiting_for_photo.state:
        await state.clear()
        await send_safe_message(bot, chat_id, '❌ Send a photo, not text')
        return True

    return False
