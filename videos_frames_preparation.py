# frames preparation from videos:
# video file -> set of frames.
# data structure: data -> train(test) -> video_dir -> videofile, video_frames_dir
import cv2
import numpy as np
from pathlib import Path

import video_files_downloading as vfd
import global_vars as gv

class Videos_Frames_Decompositor:
	def __init__(self):
		self.data_root_path = Path(gv.DATA_ROOT_DIRNAME)
		self.video_pathes = vfd.main(gv.VIDEOS_URLS)

	def main(self):
		for dataset_type, video_pathes in self.video_pathes.items():
			for video_path in video_pathes:
				self.decompose_video_to_frames(video_path)

	def decompose_video_to_frames(self, video_path: Path):
		video_frames_path = self.get_video_frames_path(video_path)
		video = cv2.VideoCapture(video_path)
		frames_counter = 0
		while video.isOpened():
			read_frame_success, frame = video.read()
			if read_frame_success:
				frames_counter += 1
				self.save_frame_as_image(
					frame = frame,
					frames_counter = frames_counter,
					video_frames_path = video_frames_path
				)
			elif not read_frame_success:
				print("Video was finished!")
				break
			if cv2.waitKey(1) & 0xFF == ord("q"):
				break
		video.release()
		cv2.destroyAllWindows()

	def get_video_frames_path(self, video_path: Path) -> Path:
		video_dir_path = video_path.parent
		video_frames_path = video_dir_path / gv.VIDEO_FRAMES_DIRNAME
		video_frames_path.mkdir(parents = True, exist_ok = True)
		return video_frames_path

	def save_frame_as_image(self, frame: np.array, frames_counter: int, video_frames_path: Path):
		frame_image_name = f"frame_{frames_counter}.png"
		frame_path = video_frames_path / frame_image_name
		cv2.imwrite(frame_path, frame)

if __name__ == "__main__":
	video_decompositor = Videos_Frames_Decompositor()
	video_decompositor.main()