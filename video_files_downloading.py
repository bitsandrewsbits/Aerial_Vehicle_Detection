# downloading video files
from pathlib import Path
import requests

import global_vars as gv
import shared_functions as sf

def main(video_urls: dict) -> dict[Path]:
	video_pathes = {
		"train": [],
		"test": []
	}
	video_dirnames = {
		"train": [],
		"test": []
	}
	datasets_pathes = create_dirs_for_datasets()
	for dataset_type, video_urls in video_urls.items():
		for video_url in video_urls:
			video_dirname = get_video_dirname(video_url)
			video_dirnames[dataset_type].append(video_dirname)
			video_dir_path = datasets_pathes[dataset_type] / f"video_{video_dirname}_dataset"
			video_dir_path.mkdir(parents = True, exist_ok = True)
			video_path = download_video_file(
				url = video_url,
				video_dir_path = video_dir_path,
				video_dirname = video_dirname
			)
			video_pathes[dataset_type].append(video_path)
	sf.save_video_dirnames_to_JSON(video_dirnames)
	return video_pathes

def create_dirs_for_datasets() -> dict[Path]:
	print("[INFO] Creating train/test dirs for future datasets...")
	root_data_path = Path(gv.DATA_ROOT_DIRNAME)
	root_data_path.mkdir(parents = True, exist_ok = True)
	train_dir_path = root_data_path / "train"
	train_dir_path.mkdir(parents = True, exist_ok = True)
	test_dir_path = root_data_path / "test"
	test_dir_path.mkdir(parents = True, exist_ok = True)
	datasets_pathes = {
		"train": train_dir_path,
		"test": test_dir_path
	}
	return datasets_pathes

def download_video_file(url: str, video_dir_path: Path, video_dirname: str):
	video_path = video_dir_path / f"drone_video_{video_dirname}.mp4"
	if video_path.exists():
		print("[WARN] video already exists!")
	else:
		with open(video_path, "wb") as f:
			request = requests.get(url)
			print(f"Downloading video from {url}...")
			f.write(request.content)
	return video_path

def get_video_dirname(url: str):
	video_filename = url.split('/')[-2]
	return video_filename

if __name__ == "__main__":
	video_pathes = main(gv.VIDEOS_URLS)
	print(video_pathes)