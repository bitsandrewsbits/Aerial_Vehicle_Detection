DATA_ROOT_DIRNAME = "data"

DATASET_ROOT_DIRNAME = "dataset"
DATASET_IMAGES_DIRNAME = "images"
DATASET_LABELS_DIRNAME = "labels"

VIDEOS_URLS = {
	"train": [
		"https://www.pexels.com/download/video/8968356/", 
		"https://www.pexels.com/download/video/5382494/",
		"https://www.pexels.com/download/video/8457857/",
		"https://www.pexels.com/download/video/3405804/"
	],
	"test": [
		"https://www.pexels.com/download/video/32179597/"
	]
}
DATASETS_VIDEOS_FILENAMES_CONFIG = "datasets_videos_filenames.json"
VIDEO_FRAME_EXTRACT_PERIOD_FOR_DATASET = 4

MODELS_DIRNAME = "models"
VEHICLE_DETECTION_MODEL_NAME = "yolo26n.pt"
COCO_VEHICLE_CLASSES = ["car", "motorcycle", "bus", "truck"]
TARGET_VEHICLE_CLASS = "vehicle"
TARGET_VEHICLE_CLASS_ID = "0"

ARCHIVED_DATASETS_ROOT_DIRNAME = "archived_datasets"
ARCHIVED_DATASET_FILENAME = "vehicle_detection_dataset"