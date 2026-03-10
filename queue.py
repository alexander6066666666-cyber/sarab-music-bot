queues = {}


def add(chat_id, url):

    if chat_id not in queues:
        queues[chat_id] = []

    queues[chat_id].append(url)


def next_song(chat_id):

    if chat_id in queues and queues[chat_id]:
        return queues[chat_id].pop(0)

    return None


def clear(chat_id):

    if chat_id in queues:
        queues[chat_id] = []