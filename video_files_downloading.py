# downloading video files
from pathlib import Path
import requests

import global_vars as gv
import shared_functions as sf

def main(video_urls: dict) -> dict[Path]:
	video_paths = {
		"train": [],
		"test": []
	}
	video_filenames = {
		"train": [],
		"test": []
	}
	datasets_paths = create_dirs_for_datasets()
	for dataset_type, video_urls in video_urls.items():
		for video_url in video_urls:
			video_filename = get_video_filename(video_url)
			video_filenames[dataset_type].append(video_filename)
			dataset_video_path = datasets_paths[dataset_type]
			dataset_video_path.mkdir(parents = True, exist_ok = True)
			video_path = download_video_file(
				url = video_url,
				video_dir_path = dataset_video_path,
				video_filename = video_filename
			)
			video_paths[dataset_type].append(video_path)
	sf.save_video_filenames_to_JSON(video_filenames)
	return video_paths

def create_dirs_for_datasets() -> dict[Path]:
	print("[INFO] Creating train/test dirs for future datasets...")
	root_data_path = Path(gv.DATA_ROOT_DIRNAME)
	root_data_path.mkdir(parents = True, exist_ok = True)
	train_dir_path = root_data_path / "train"
	train_dir_path.mkdir(parents = True, exist_ok = True)
	test_dir_path = root_data_path / "test"
	test_dir_path.mkdir(parents = True, exist_ok = True)
	datasets_paths = {
		"train": train_dir_path,
		"test": test_dir_path
	}
	return datasets_paths

def download_video_file(url: str, video_dir_path: Path, video_filename: str):
	video_path = video_dir_path / f"{video_filename}.mp4"
	if video_path.exists():
		print("[WARN] video already exists!")
	else:
		with open(video_path, "wb") as f:
			request = requests.get(url)
			print(f"Downloading video from {url}...")
			f.write(request.content)
	return video_path

def get_video_filename(url: str):
	video_filename = url.split('/')[-2]
	return video_filename

if __name__ == "__main__":
	video_paths = main(gv.VIDEOS_URLS)
	print(video_paths)