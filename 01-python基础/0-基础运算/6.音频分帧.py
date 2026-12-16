def frame_audio(waveform, frame_size, hop_size):
    """
    将音频信号分帧
    :param waveform: 音频信号
    :param frame_size: 帧大小
    :param hop_size: 帧移
    :return: 分帧后的音频信号
    """
    num_frames = (len(waveform) - frame_size) // hop_size + 1
    frames = []
    for i in range(num_frames):
        if len(waveform) < 1:
            return []
        start = i * hop_size
        end = start + frame_size
        frames.append(waveform[start:end])
    return frames


