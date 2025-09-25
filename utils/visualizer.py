"""
Visualization utilities for Traffic Prediction and Management System
"""

import numpy as np
import cv2
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Optional, Tuple, Any
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class TrafficVisualizer:
    """
    Visualization utilities for traffic management system
    """
    
    def __init__(self):
        """Initialize visualizer"""
        self.colors = {
            'car': (0, 255, 0),      # Green
            'truck': (255, 0, 0),     # Blue
            'bus': (0, 0, 255),       # Red
            'motorcycle': (255, 255, 0),  # Cyan
            'bicycle': (255, 0, 255),  # Magenta
            'rider': (0, 255, 255),   # Yellow
            'default': (128, 128, 128)  # Gray
        }
        
        # Set matplotlib style
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def create_integrated_visualization(self, 
                                      results: Dict[str, Any],
                                      image_size: Tuple[int, int] = (1200, 800)) -> np.ndarray:
        """
        Create integrated visualization of all analysis results
        
        Args:
            results: Analysis results dictionary
            image_size: Size of output image
            
        Returns:
            Visualization image
        """
        try:
            # Create base image
            img = np.ones((image_size[1], image_size[0], 3), dtype=np.uint8) * 255
            
            # Add title
            img = self._add_title(img, "Traffic Prediction and Management System")
            
            # Add traffic prediction visualization
            if 'traffic_prediction' in results:
                img = self._add_traffic_prediction(img, results['traffic_prediction'])
            
            # Add vehicle detection visualization
            if 'vehicle_detection' in results:
                img = self._add_vehicle_detection(img, results['vehicle_detection'])
            
            # Add traffic density visualization
            if 'traffic_density' in results:
                img = self._add_traffic_density(img, results['traffic_density'])
            
            # Add signal control visualization
            if 'signal_control' in results:
                img = self._add_signal_control(img, results['signal_control'])
            
            # Add recommendations
            if 'recommendations' in results:
                img = self._add_recommendations(img, results['recommendations'])
            
            logger.info("Integrated visualization created successfully")
            return img
            
        except Exception as e:
            logger.error(f"Error creating integrated visualization: {e}")
            raise
    
    def _add_title(self, img: np.ndarray, title: str) -> np.ndarray:
        """
        Add title to image
        
        Args:
            img: Input image
            title: Title text
            
        Returns:
            Image with title
        """
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1.5
        color = (0, 0, 0)
        thickness = 3
        
        # Get text size
        (text_width, text_height), _ = cv2.getTextSize(title, font, font_scale, thickness)
        
        # Center text
        x = (img.shape[1] - text_width) // 2
        y = 50
        
        # Add text
        cv2.putText(img, title, (x, y), font, font_scale, color, thickness)
        
        return img
    
    def _add_traffic_prediction(self, img: np.ndarray, prediction_data: Dict) -> np.ndarray:
        """
        Add traffic prediction visualization
        
        Args:
            img: Input image
            prediction_data: Prediction data dictionary
            
        Returns:
            Image with traffic prediction visualization
        """
        try:
            # Create subplot for traffic prediction
            y_start = 100
            y_end = 300
            x_start = 50
            x_end = 550
            
            # Draw background
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (240, 240, 240), -1)
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 0), 2)
            
            # Add title
            cv2.putText(img, "Traffic Prediction", (x_start + 10, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            
            # Get prediction data
            predicted_flow = prediction_data.get('predicted_flow', [])
            prediction_horizon = prediction_data.get('prediction_horizon', 3)
            
            if predicted_flow:
                # Create simple line chart
                flow_values = np.array(predicted_flow).flatten()
                if len(flow_values) > 0:
                    # Normalize values to fit in the plot area
                    max_val = np.max(flow_values)
                    min_val = np.min(flow_values)
                    
                    if max_val > min_val:
                        normalized_values = (flow_values - min_val) / (max_val - min_val)
                    else:
                        normalized_values = np.ones_like(flow_values) * 0.5
                    
                    # Draw line chart
                    plot_height = y_end - y_start - 60
                    plot_width = x_end - x_start - 20
                    
                    for i in range(len(normalized_values) - 1):
                        x1 = x_start + 10 + int(i * plot_width / len(normalized_values))
                        y1 = y_end - 30 - int(normalized_values[i] * plot_height)
                        x2 = x_start + 10 + int((i + 1) * plot_width / len(normalized_values))
                        y2 = y_end - 30 - int(normalized_values[i + 1] * plot_height)
                        
                        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    
                    # Add value labels
                    cv2.putText(img, f"Max: {max_val:.2f}", (x_start + 10, y_end - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
                    cv2.putText(img, f"Min: {min_val:.2f}", (x_start + 100, y_end - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
            
            return img
            
        except Exception as e:
            logger.warning(f"Error adding traffic prediction visualization: {e}")
            return img
    
    def _add_vehicle_detection(self, img: np.ndarray, detection_data: Dict) -> np.ndarray:
        """
        Add vehicle detection visualization
        
        Args:
            img: Input image
            detection_data: Detection data dictionary
            
        Returns:
            Image with vehicle detection visualization
        """
        try:
            # Create subplot for vehicle detection
            y_start = 100
            y_end = 300
            x_start = 600
            x_end = 1100
            
            # Draw background
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (240, 240, 240), -1)
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 0), 2)
            
            # Add title
            cv2.putText(img, "Vehicle Detection", (x_start + 10, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            
            # Get detection data
            num_vehicles = detection_data.get('num_vehicles', 0)
            detections = detection_data.get('detections', [])
            
            # Add vehicle count
            cv2.putText(img, f"Total Vehicles: {num_vehicles}", (x_start + 10, y_start + 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            
            # Add vehicle type breakdown
            vehicle_types = {}
            for detection in detections:
                class_name = detection.get('class_name', 'unknown')
                vehicle_types[class_name] = vehicle_types.get(class_name, 0) + 1
            
            y_offset = 90
            for vehicle_type, count in vehicle_types.items():
                color = self.colors.get(vehicle_type, self.colors['default'])
                cv2.putText(img, f"{vehicle_type}: {count}", (x_start + 10, y_start + y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
                y_offset += 25
            
            return img
            
        except Exception as e:
            logger.warning(f"Error adding vehicle detection visualization: {e}")
            return img
    
    def _add_traffic_density(self, img: np.ndarray, density_data: Dict) -> np.ndarray:
        """
        Add traffic density visualization
        
        Args:
            img: Input image
            density_data: Density data dictionary
            
        Returns:
            Image with traffic density visualization
        """
        try:
            # Create subplot for traffic density
            y_start = 350
            y_end = 550
            x_start = 50
            x_end = 550
            
            # Draw background
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (240, 240, 240), -1)
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 0), 2)
            
            # Add title
            cv2.putText(img, "Traffic Density", (x_start + 10, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            
            # Get density data
            total_vehicles = density_data.get('total_vehicles', 0)
            density_level = density_data.get('density_level', 'Unknown')
            vehicle_types = density_data.get('vehicle_types', {})
            
            # Add density level
            density_color = self._get_density_color(density_level)
            cv2.putText(img, f"Density Level: {density_level}", (x_start + 10, y_start + 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, density_color, 2)
            
            # Add total vehicles
            cv2.putText(img, f"Total Vehicles: {total_vehicles}", (x_start + 10, y_start + 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            
            # Add vehicle type breakdown
            y_offset = 120
            for vehicle_type, count in vehicle_types.items():
                color = self.colors.get(vehicle_type, self.colors['default'])
                cv2.putText(img, f"{vehicle_type}: {count}", (x_start + 10, y_start + y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
                y_offset += 20
            
            return img
            
        except Exception as e:
            logger.warning(f"Error adding traffic density visualization: {e}")
            return img
    
    def _add_signal_control(self, img: np.ndarray, control_data: Dict) -> np.ndarray:
        """
        Add signal control visualization
        
        Args:
            img: Input image
            control_data: Control data dictionary
            
        Returns:
            Image with signal control visualization
        """
        try:
            # Create subplot for signal control
            y_start = 350
            y_end = 550
            x_start = 600
            x_end = 1100
            
            # Draw background
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (240, 240, 240), -1)
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 0), 2)
            
            # Add title
            cv2.putText(img, "Signal Control", (x_start + 10, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            
            # Get control data
            total_reward = control_data.get('total_reward', 0)
            total_steps = control_data.get('total_steps', 0)
            mean_reward = control_data.get('mean_reward', 0)
            final_waiting_time = control_data.get('final_waiting_time', 0)
            
            # Add control metrics
            cv2.putText(img, f"Total Reward: {total_reward:.2f}", (x_start + 10, y_start + 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            cv2.putText(img, f"Total Steps: {total_steps}", (x_start + 10, y_start + 85), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            cv2.putText(img, f"Mean Reward: {mean_reward:.2f}", (x_start + 10, y_start + 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            cv2.putText(img, f"Final Waiting Time: {final_waiting_time:.2f}", (x_start + 10, y_start + 135), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            
            return img
            
        except Exception as e:
            logger.warning(f"Error adding signal control visualization: {e}")
            return img
    
    def _add_recommendations(self, img: np.ndarray, recommendations: List[str]) -> np.ndarray:
        """
        Add recommendations visualization
        
        Args:
            img: Input image
            recommendations: List of recommendations
            
        Returns:
            Image with recommendations
        """
        try:
            # Create subplot for recommendations
            y_start = 600
            y_end = 750
            x_start = 50
            x_end = 1100
            
            # Draw background
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (240, 240, 240), -1)
            cv2.rectangle(img, (x_start, y_start), (x_end, y_end), (0, 0, 0), 2)
            
            # Add title
            cv2.putText(img, "Recommendations", (x_start + 10, y_start + 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
            
            # Add recommendations
            y_offset = 60
            for i, recommendation in enumerate(recommendations[:5]):  # Limit to 5 recommendations
                cv2.putText(img, f"• {recommendation}", (x_start + 10, y_start + y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
                y_offset += 25
            
            return img
            
        except Exception as e:
            logger.warning(f"Error adding recommendations visualization: {e}")
            return img
    
    def _get_density_color(self, density_level: str) -> Tuple[int, int, int]:
        """
        Get color for density level
        
        Args:
            density_level: Density level string
            
        Returns:
            BGR color tuple
        """
        density_colors = {
            'No Traffic': (0, 255, 0),      # Green
            'Light Traffic': (0, 255, 255),  # Yellow
            'Moderate Traffic': (0, 165, 255),  # Orange
            'Heavy Traffic': (0, 0, 255),   # Red
            'Very Heavy Traffic': (128, 0, 128)  # Purple
        }
        
        return density_colors.get(density_level, (0, 0, 0))
    
    def create_traffic_flow_chart(self, 
                                traffic_data: np.ndarray,
                                title: str = "Traffic Flow Over Time",
                                save_path: Optional[str] = None) -> plt.Figure:
        """
        Create traffic flow chart
        
        Args:
            traffic_data: Traffic data array
            title: Chart title
            save_path: Path to save chart
            
        Returns:
            Matplotlib figure
        """
        try:
            fig, ax = plt.subplots(figsize=(12, 6))
            
            # Plot traffic flow
            time_steps = range(len(traffic_data))
            ax.plot(time_steps, traffic_data, linewidth=2, color='blue', alpha=0.7)
            ax.fill_between(time_steps, traffic_data, alpha=0.3, color='blue')
            
            # Customize chart
            ax.set_title(title, fontsize=16, fontweight='bold')
            ax.set_xlabel('Time Steps', fontsize=12)
            ax.set_ylabel('Traffic Flow', fontsize=12)
            ax.grid(True, alpha=0.3)
            
            # Add statistics
            mean_flow = np.mean(traffic_data)
            max_flow = np.max(traffic_data)
            min_flow = np.min(traffic_data)
            
            ax.axhline(y=mean_flow, color='red', linestyle='--', alpha=0.7, 
                      label=f'Mean: {mean_flow:.2f}')
            ax.axhline(y=max_flow, color='green', linestyle='--', alpha=0.7, 
                      label=f'Max: {max_flow:.2f}')
            ax.axhline(y=min_flow, color='orange', linestyle='--', alpha=0.7, 
                      label=f'Min: {min_flow:.2f}')
            
            ax.legend()
            
            if save_path:
                fig.savefig(save_path, dpi=300, bbox_inches='tight')
                logger.info(f"Traffic flow chart saved to {save_path}")
            
            return fig
            
        except Exception as e:
            logger.error(f"Error creating traffic flow chart: {e}")
            raise
    
    def create_detection_visualization(self, 
                                     image: np.ndarray,
                                     detections: List[Dict],
                                     save_path: Optional[str] = None) -> np.ndarray:
        """
        Create vehicle detection visualization
        
        Args:
            image: Input image
            detections: List of detections
            save_path: Path to save visualization
            
        Returns:
            Annotated image
        """
        try:
            annotated_image = image.copy()
            
            for detection in detections:
                bbox = detection.get('bbox', [])
                class_name = detection.get('class_name', 'unknown')
                confidence = detection.get('confidence', 0.0)
                
                if len(bbox) >= 4:
                    x1, y1, x2, y2 = map(int, bbox[:4])
                    
                    # Get color for class
                    color = self.colors.get(class_name, self.colors['default'])
                    
                    # Draw bounding box
                    cv2.rectangle(annotated_image, (x1, y1), (x2, y2), color, 2)
                    
                    # Draw label
                    label = f"{class_name}: {confidence:.2f}"
                    label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
                    
                    # Draw label background
                    cv2.rectangle(annotated_image, (x1, y1 - label_size[1] - 10), 
                                (x1 + label_size[0], y1), color, -1)
                    
                    # Draw label text
                    cv2.putText(annotated_image, label, (x1, y1 - 5), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            if save_path:
                cv2.imwrite(save_path, annotated_image)
                logger.info(f"Detection visualization saved to {save_path}")
            
            return annotated_image
            
        except Exception as e:
            logger.error(f"Error creating detection visualization: {e}")
            raise
    
    def create_signal_control_chart(self, 
                                  control_data: Dict,
                                  title: str = "Signal Control Performance",
                                  save_path: Optional[str] = None) -> plt.Figure:
        """
        Create signal control performance chart
        
        Args:
            control_data: Control data dictionary
            title: Chart title
            save_path: Path to save chart
            
        Returns:
            Matplotlib figure
        """
        try:
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
            
            # Plot reward over time
            if 'rewards_received' in control_data:
                rewards = control_data['rewards_received']
                ax1.plot(rewards, linewidth=2, color='blue', alpha=0.7)
                ax1.set_title('Reward Over Time', fontsize=14)
                ax1.set_xlabel('Steps')
                ax1.set_ylabel('Reward')
                ax1.grid(True, alpha=0.3)
            
            # Plot actions taken
            if 'actions_taken' in control_data:
                actions = control_data['actions_taken']
                action_counts = np.bincount(actions)
                action_labels = ['North', 'East', 'South', 'West']
                
                ax2.bar(action_labels[:len(action_counts)], action_counts, 
                       color=['red', 'yellow', 'green', 'blue'], alpha=0.7)
                ax2.set_title('Actions Taken Distribution', fontsize=14)
                ax2.set_xlabel('Action')
                ax2.set_ylabel('Count')
                ax2.grid(True, alpha=0.3)
            
            plt.suptitle(title, fontsize=16, fontweight='bold')
            plt.tight_layout()
            
            if save_path:
                fig.savefig(save_path, dpi=300, bbox_inches='tight')
                logger.info(f"Signal control chart saved to {save_path}")
            
            return fig
            
        except Exception as e:
            logger.error(f"Error creating signal control chart: {e}")
            raise


if __name__ == "__main__":
    # Example usage
    visualizer = TrafficVisualizer()
    
    # Example: Create integrated visualization
    sample_results = {
        'traffic_prediction': {
            'predicted_flow': [0.5, 0.6, 0.7, 0.8, 0.9],
            'prediction_horizon': 3
        },
        'vehicle_detection': {
            'num_vehicles': 15,
            'detections': [
                {'class_name': 'car', 'confidence': 0.9, 'bbox': [100, 100, 200, 200]},
                {'class_name': 'truck', 'confidence': 0.8, 'bbox': [300, 150, 450, 300]}
            ]
        },
        'traffic_density': {
            'total_vehicles': 15,
            'density_level': 'Moderate Traffic',
            'vehicle_types': {'car': 10, 'truck': 3, 'bus': 2}
        },
        'signal_control': {
            'total_reward': 150.5,
            'total_steps': 1000,
            'mean_reward': 0.15,
            'final_waiting_time': 25.3
        },
        'recommendations': [
            'Moderate traffic detected - normal operation',
            'Consider adaptive signal timing for peak hours'
        ]
    }
    
    # Create visualization
    visualization = visualizer.create_integrated_visualization(sample_results)
    
    # Save visualization
    cv2.imwrite('output/integrated_visualization.jpg', visualization)
    print("Integrated visualization created and saved!")
