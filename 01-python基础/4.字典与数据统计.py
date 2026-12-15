def count_events(labels):
    """
    统计事件标签的数量
    :param labels: 事件标签列表
    :return: 事件标签及其数量的字典
    """
    event_count ={}
    for label in labels:
        if label in event_count:
            event_count[label] += 1
        else:
            event_count[label] = 1
    return event_count

print(count_events([
    "dog", "speech", "car",
    "dog", "speech", "dog"
]))

print(count_events([
    "music", "music", "car"
]))

print(count_events(["dog"]))

print(count_events([]))

