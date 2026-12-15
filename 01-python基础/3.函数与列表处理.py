def mean_amplitude(waveform):
    """
    计算波形的平均幅值
    :param waveform: 输入波形数据，列表或数组形式
    :return: 平均幅值
    """
    if not waveform:
        return 0
    num_samples = len(waveform)
    total_amplitude = sum(abs(value) for value in waveform)
    return total_amplitude / num_samples if num_samples > 0 else 0

print(mean_amplitude([-0.5, 0.5, -1.0, 1.0]))
print(mean_amplitude([0.0, 0.0, 0.0]))
print(mean_amplitude([-2.0, 2.0]))

def mean_amplitude_no_sum(waveform):
    if not waveform:
        return 0.0
    num_samples = len(waveform)
    total_amplitude = 0
    for value in waveform:
        total_amplitude += abs(value)
    return total_amplitude / num_samples

print(mean_amplitude_no_sum([-0.5, 0.5, -1.0, 1.0]))
print(mean_amplitude_no_sum([0.0, 0.0, 0.0]))
print(mean_amplitude_no_sum([-2.0, 2.0]))
print(mean_amplitude_no_sum([]))
    