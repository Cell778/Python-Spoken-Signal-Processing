class AudioClip:
    def __init__(self, waveform, sample_rate):
        self.waveform=waveform
        self.sample_rate=sample_rate

    def duration(self):
        """
        计算音频时长
        :return: 音频时长（秒）
        """
        return len(self.waveform) / self.sample_rate

    def peak(self):
        """
        计算音频峰值幅度
        :return: 音频峰值幅度
        """
        if not self.waveform:
            raise ValueError("音频波形为空")
        return max(abs(sample) for sample in self.waveform)

audio = AudioClip(
    waveform=[0.1, -0.8, 0.3, 0.5],
    sample_rate=2
)

print(audio.waveform)
print(audio.sample_rate)
print(audio.duration())
print(audio.peak())
