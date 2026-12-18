# frames preparation from videos:
# video file -> set of frames.
import cv2
import numpy as np
from pathlib import Path
import os

import video_files_downloading as vfd
import global_vars as gv

class Dataset_Videos_Frames_Decompositor:
	def __init__(self):
		self.dataset_root_path = Path(gv.DATASET_ROOT_DIRNAME)
		self.video_pathes = vfd.main(gv.VIDEOS_URLS)
		self.frames_counter = 0

	def main(self):
		self.create_main_dataset_dirs()
		for dataset_type, video_pathes in self.video_pathes.items():
			dataset_type_dir_path = self.dataset_images_path / dataset_type
			dataset_type_dir_path.mkdir(parents = True, exist_ok = True)
			if os.listdir(dataset_type_dir_path) != []:
				print(f"[WARN] Images dir for {dataset_type}-dataset already existed!")
			else:
				print(f"[INFO] Videos decomposing by frames for {dataset_type}-dataset...")
				self.frames_counter = 0
				for video_path in video_pathes:
					self.decompose_video_to_frames(video_path, dataset_type_dir_path)

	def create_main_dataset_dirs(self):
		print("[INFO] Creating root and images dataset dirs...")
		self.dataset_root_path = Path(gv.DATASET_ROOT_DIRNAME)
		self.dataset_root_path.mkdir(parents = True, exist_ok = True)
		self.dataset_images_path = self.dataset_root_path / gv.DATASET_IMAGES_DIRNAME
		self.dataset_images_path.mkdir(parents = True, exist_ok = True)

	def decompose_video_to_frames(self, video_path: Path, video_frames_path: Path):
		video = cv2.VideoCapture(video_path)
		while video.isOpened():
			read_frame_success, frame = video.read()
			if read_frame_success:
				self.frames_counter += 1
				if self.frames_counter % gv.VIDEO_FRAME_EXTRACT_PERIOD_FOR_DATASET == 0:
					self.save_frame_as_image(
						frame = frame,
						frames_counter = self.frames_counter,
						video_frames_path = video_frames_path
					)
			elif not read_frame_success:
				print("Video was finished!")
				break
			if cv2.waitKey(1) & 0xFF == ord("q"):
				break
		video.release()
		cv2.destroyAllWindows()

	def save_frame_as_image(self, frame: np.array, frames_counter: int, video_frames_path: Path):
		frame_image_name = f"frame_{frames_counter}.png"
		frame_path = video_frames_path / frame_image_name
		cv2.imwrite(frame_path, frame)

if __name__ == "__main__":
	video_decompositor = Dataset_Videos_Frames_Decompositor()
	video_decompositor.main()