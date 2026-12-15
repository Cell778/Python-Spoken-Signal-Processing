def to_mono(waveform):
    """
    将立体声波形转换为单声道波形
    :param waveform: 输入波形数据，列表或数组形式
    :return: 单声道波形数据，列表形式
    """
    
    num_channels = len(waveform)
    num_samples = len(waveform[0])
    mono_waveform = []
    for i in range(num_samples):
        sample_sum = 0
        for j in range(num_channels):
            sample_sum += waveform[j][i]
        mono_waveform.append(sample_sum / num_channels)

    return mono_waveform

print(to_mono([[1, 2, 3, 4], [5, 6, 7, 8]]))
print(to_mono([[1, 2], [3, 4], [5, 6]]))
print(to_mono([[1, 2, 3]]))
print(to_mono([[1, -2, 3], [-1, 2, -3]]))