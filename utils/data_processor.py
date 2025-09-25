"""
Data processing utilities for Traffic Prediction and Management System
"""

import numpy as np
import pandas as pd
import cv2
from pathlib import Path
from typing import List, Dict, Tuple, Optional, Union
import logging
import json
import pickle

logger = logging.getLogger(__name__)


class DataProcessor:
    """
    Data processing utilities for traffic management system
    """
    
    def __init__(self):
        """Initialize data processor"""
        pass
    
    def load_pems_data(self, data_path: str, adj_path: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Load PEMS-BAY dataset
        
        Args:
            data_path: Path to PEMS data file
            adj_path: Path to adjacency matrix file
            
        Returns:
            Tuple of (traffic_data, adjacency_matrix)
        """
        try:
            # Load traffic data
            traffic_data = np.load(data_path)
            logger.info(f"Loaded PEMS traffic data: {traffic_data.shape}")
            
            # Load adjacency matrix
            with open(adj_path, 'rb') as f:
                adj_data = pickle.load(f)
                adjacency_matrix = adj_data['adj_mx']
            
            logger.info(f"Loaded adjacency matrix: {adjacency_matrix.shape}")
            return traffic_data, adjacency_matrix
            
        except Exception as e:
            logger.error(f"Error loading PEMS data: {e}")
            raise
    
    def preprocess_traffic_data(self, 
                               data: np.ndarray,
                               normalize: bool = True,
                               remove_outliers: bool = True,
                               outlier_threshold: float = 3.0) -> np.ndarray:
        """
        Preprocess traffic data
        
        Args:
            data: Raw traffic data
            normalize: Whether to normalize data
            remove_outliers: Whether to remove outliers
            outlier_threshold: Z-score threshold for outlier removal
            
        Returns:
            Preprocessed data
        """
        try:
            processed_data = data.copy()
            
            # Remove outliers
            if remove_outliers:
                processed_data = self._remove_outliers(processed_data, outlier_threshold)
            
            # Normalize data
            if normalize:
                processed_data = self._normalize_data(processed_data)
            
            logger.info(f"Preprocessed traffic data: {processed_data.shape}")
            return processed_data
            
        except Exception as e:
            logger.error(f"Error preprocessing traffic data: {e}")
            raise
    
    def _remove_outliers(self, data: np.ndarray, threshold: float) -> np.ndarray:
        """
        Remove outliers using Z-score method
        
        Args:
            data: Input data
            threshold: Z-score threshold
            
        Returns:
            Data with outliers removed
        """
        # Calculate Z-scores
        mean = np.mean(data)
        std = np.std(data)
        z_scores = np.abs((data - mean) / std)
        
        # Replace outliers with mean
        data_clean = data.copy()
        data_clean[z_scores > threshold] = mean
        
        return data_clean
    
    def _normalize_data(self, data: np.ndarray) -> np.ndarray:
        """
        Normalize data to [0, 1] range
        
        Args:
            data: Input data
            
        Returns:
            Normalized data
        """
        data_min = np.min(data)
        data_max = np.max(data)
        
        if data_max > data_min:
            normalized_data = (data - data_min) / (data_max - data_min)
        else:
            normalized_data = data
        
        return normalized_data
    
    def create_sequences(self, 
                        data: np.ndarray,
                        sequence_length: int,
                        prediction_horizon: int) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create sequences for LSTM training
        
        Args:
            data: Input data
            sequence_length: Length of input sequences
            prediction_horizon: Length of prediction sequences
            
        Returns:
            Tuple of (X, y) sequences
        """
        try:
            X, y = [], []
            
            for i in range(sequence_length, len(data) - prediction_horizon + 1):
                X.append(data[i-sequence_length:i])
                y.append(data[i:i+prediction_horizon])
            
            X = np.array(X)
            y = np.array(y)
            
            logger.info(f"Created sequences: X={X.shape}, y={y.shape}")
            return X, y
            
        except Exception as e:
            logger.error(f"Error creating sequences: {e}")
            raise
    
    def load_bdd100k_data(self, 
                         images_dir: str,
                         labels_dir: str,
                         split: str = 'val') -> List[Dict]:
        """
        Load BDD100K dataset
        
        Args:
            images_dir: Path to images directory
            labels_dir: Path to labels directory
            split: Dataset split ('train', 'val', 'test')
            
        Returns:
            List of data samples
        """
        try:
            images_path = Path(images_dir) / split
            labels_path = Path(labels_dir) / split
            
            if not images_path.exists():
                raise FileNotFoundError(f"Images directory not found: {images_path}")
            
            data_samples = []
            
            # Get all image files
            image_files = list(images_path.glob('*.jpg'))
            
            for image_file in image_files:
                # Get corresponding label file
                label_file = labels_path / f"{image_file.stem}.json"
                
                sample = {
                    'image_path': str(image_file),
                    'label_path': str(label_file) if label_file.exists() else None,
                    'image_id': image_file.stem
                }
                data_samples.append(sample)
            
            logger.info(f"Loaded {len(data_samples)} BDD100K samples for {split} split")
            return data_samples
            
        except Exception as e:
            logger.error(f"Error loading BDD100K data: {e}")
            raise
    
    def preprocess_image(self, 
                        image: np.ndarray,
                        target_size: Tuple[int, int] = (640, 640),
                        normalize: bool = True) -> np.ndarray:
        """
        Preprocess image for YOLO detection
        
        Args:
            image: Input image
            target_size: Target image size
            normalize: Whether to normalize pixel values
            
        Returns:
            Preprocessed image
        """
        try:
            # Resize image
            resized_image = cv2.resize(image, target_size)
            
            # Normalize if requested
            if normalize:
                resized_image = resized_image.astype(np.float32) / 255.0
            
            return resized_image
            
        except Exception as e:
            logger.error(f"Error preprocessing image: {e}")
            raise
    
    def parse_bdd100k_labels(self, label_path: str) -> List[Dict]:
        """
        Parse BDD100K label file
        
        Args:
            label_path: Path to label file
            
        Returns:
            List of annotations
        """
        try:
            with open(label_path, 'r') as f:
                label_data = json.load(f)
            
            annotations = []
            
            for frame in label_data.get('frames', []):
                for obj in frame.get('objects', []):
                    if obj.get('category') in ['car', 'truck', 'bus', 'motorcycle', 'bicycle']:
                        annotation = {
                            'bbox': obj.get('box2d', {}),
                            'category': obj.get('category'),
                            'attributes': obj.get('attributes', {}),
                            'frame_id': frame.get('name', '')
                        }
                        annotations.append(annotation)
            
            return annotations
            
        except Exception as e:
            logger.error(f"Error parsing BDD100K labels: {e}")
            return []
    
    def create_yolo_dataset(self, 
                          bdd100k_data: List[Dict],
                          output_dir: str,
                          train_split: float = 0.8) -> Dict[str, str]:
        """
        Create YOLO dataset from BDD100K data
        
        Args:
            bdd100k_data: BDD100K data samples
            output_dir: Output directory for YOLO dataset
            train_split: Fraction of data for training
            
        Returns:
            Dictionary with dataset paths
        """
        try:
            output_path = Path(output_dir)
            output_path.mkdir(parents=True, exist_ok=True)
            
            # Create directories
            (output_path / 'images' / 'train').mkdir(parents=True, exist_ok=True)
            (output_path / 'images' / 'val').mkdir(parents=True, exist_ok=True)
            (output_path / 'labels' / 'train').mkdir(parents=True, exist_ok=True)
            (output_path / 'labels' / 'val').mkdir(parents=True, exist_ok=True)
            
            # Split data
            split_idx = int(len(bdd100k_data) * train_split)
            train_data = bdd100k_data[:split_idx]
            val_data = bdd100k_data[split_idx:]
            
            # Process training data
            for i, sample in enumerate(train_data):
                self._process_yolo_sample(sample, output_path / 'images' / 'train', 
                                        output_path / 'labels' / 'train', i)
            
            # Process validation data
            for i, sample in enumerate(val_data):
                self._process_yolo_sample(sample, output_path / 'images' / 'val',
                                        output_path / 'labels' / 'val', i)
            
            # Create YAML file
            yaml_path = output_path / 'dataset.yaml'
            self._create_yolo_yaml(yaml_path, output_path)
            
            logger.info(f"YOLO dataset created at {output_dir}")
            return {
                'yaml_path': str(yaml_path),
                'images_dir': str(output_path / 'images'),
                'labels_dir': str(output_path / 'labels')
            }
            
        except Exception as e:
            logger.error(f"Error creating YOLO dataset: {e}")
            raise
    
    def _process_yolo_sample(self, 
                           sample: Dict,
                           images_dir: Path,
                           labels_dir: Path,
                           index: int):
        """
        Process a single sample for YOLO format
        
        Args:
            sample: Data sample
            images_dir: Images directory
            labels_dir: Labels directory
            index: Sample index
        """
        try:
            # Copy image
            image_path = Path(sample['image_path'])
            if image_path.exists():
                new_image_path = images_dir / f"{index:06d}.jpg"
                import shutil
                shutil.copy2(image_path, new_image_path)
                
                # Create label file
                if sample['label_path'] and Path(sample['label_path']).exists():
                    annotations = self.parse_bdd100k_labels(sample['label_path'])
                    self._create_yolo_label(annotations, labels_dir / f"{index:06d}.txt")
        
        except Exception as e:
            logger.warning(f"Error processing sample {index}: {e}")
    
    def _create_yolo_label(self, annotations: List[Dict], label_path: Path):
        """
        Create YOLO format label file
        
        Args:
            annotations: List of annotations
            label_path: Path to save label file
        """
        try:
            class_mapping = {
                'car': 0, 'truck': 1, 'bus': 2, 'motorcycle': 3, 'bicycle': 4
            }
            
            with open(label_path, 'w') as f:
                for ann in annotations:
                    if ann['category'] in class_mapping:
                        bbox = ann['bbox']
                        if bbox:
                            # Convert to YOLO format (normalized coordinates)
                            x_center = (bbox['x1'] + bbox['x2']) / 2 / 1280  # Assuming 1280x720 images
                            y_center = (bbox['y1'] + bbox['y2']) / 2 / 720
                            width = (bbox['x2'] - bbox['x1']) / 1280
                            height = (bbox['y2'] - bbox['y1']) / 720
                            
                            class_id = class_mapping[ann['category']]
                            f.write(f"{class_id} {x_center} {y_center} {width} {height}\n")
        
        except Exception as e:
            logger.warning(f"Error creating YOLO label: {e}")
    
    def _create_yolo_yaml(self, yaml_path: Path, dataset_path: Path):
        """
        Create YOLO dataset YAML file
        
        Args:
            yaml_path: Path to save YAML file
            dataset_path: Dataset root path
        """
        yaml_content = f"""# YOLO Dataset Configuration
path: {dataset_path}
train: images/train
val: images/val

# Number of classes
nc: 5

# Class names
names:
  0: car
  1: truck
  2: bus
  3: motorcycle
  4: bicycle
"""
        
        with open(yaml_path, 'w') as f:
            f.write(yaml_content)
    
    def calculate_traffic_metrics(self, 
                                traffic_data: np.ndarray,
                                time_window: int = 60) -> Dict[str, float]:
        """
        Calculate traffic flow metrics
        
        Args:
            traffic_data: Traffic data array
            time_window: Time window for calculations
            
        Returns:
            Dictionary of traffic metrics
        """
        try:
            metrics = {}
            
            # Basic statistics
            metrics['mean_flow'] = np.mean(traffic_data)
            metrics['std_flow'] = np.std(traffic_data)
            metrics['max_flow'] = np.max(traffic_data)
            metrics['min_flow'] = np.min(traffic_data)
            
            # Temporal patterns
            if len(traffic_data) > time_window:
                # Calculate rolling statistics
                rolling_mean = np.convolve(traffic_data, np.ones(time_window)/time_window, mode='valid')
                metrics['rolling_mean'] = np.mean(rolling_mean)
                metrics['rolling_std'] = np.std(rolling_mean)
            
            # Traffic density classification
            mean_flow = metrics['mean_flow']
            if mean_flow < 0.3:
                metrics['density_level'] = 'Low'
            elif mean_flow < 0.7:
                metrics['density_level'] = 'Medium'
            else:
                metrics['density_level'] = 'High'
            
            logger.info(f"Calculated traffic metrics: {metrics}")
            return metrics
            
        except Exception as e:
            logger.error(f"Error calculating traffic metrics: {e}")
            raise
    
    def save_processed_data(self, 
                          data: np.ndarray,
                          output_path: str,
                          metadata: Optional[Dict] = None):
        """
        Save processed data with metadata
        
        Args:
            data: Processed data
            output_path: Path to save data
            metadata: Optional metadata dictionary
        """
        try:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Save data
            np.save(output_path, data)
            
            # Save metadata
            if metadata:
                metadata_path = output_path.with_suffix('.json')
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)
            
            logger.info(f"Processed data saved to {output_path}")
            
        except Exception as e:
            logger.error(f"Error saving processed data: {e}")
            raise


if __name__ == "__main__":
    # Example usage
    processor = DataProcessor()
    
    # Example: Load and preprocess PEMS data
    try:
        traffic_data, adj_matrix = processor.load_pems_data(
            "data/pems/PEMSBAY_2022.npy",
            "data/pems/adj_mx_bay.pkl"
        )
        
        # Preprocess data
        processed_data = processor.preprocess_traffic_data(traffic_data)
        
        # Create sequences
        X, y = processor.create_sequences(processed_data, sequence_length=12, prediction_horizon=3)
        
        print(f"Loaded data shape: {traffic_data.shape}")
        print(f"Processed data shape: {processed_data.shape}")
        print(f"Sequences shape: X={X.shape}, y={y.shape}")
        
    except FileNotFoundError:
        print("PEMS data files not found. Please ensure data is downloaded.")
        print("Expected files:")
        print("- data/pems/PEMSBAY_2022.npy")
        print("- data/pems/adj_mx_bay.pkl")
