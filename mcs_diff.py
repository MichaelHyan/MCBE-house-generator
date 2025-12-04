import numpy as np
import pickle
import os
from typing import List, Optional
import time

class Diffusion3DGenerator:
    def __init__(self, grid_size: int = 8):
        self.grid_size = grid_size
        self.samples = []
        self.diffusion_rate = 0.1
        self.iterations = 100
        
    def import_samples(self, file_path: str) -> bool:
        try:
            with open(file_path, 'rb') as f:
                data = pickle.load(f)
                
            if isinstance(data, list) and len(data) == 7:
                for sample in data:
                    if (isinstance(sample, np.ndarray) and 
                        sample.shape == (self.grid_size, self.grid_size, self.grid_size)):
                        self.samples.append(sample.astype(int))
                    else:
                        print(f"样本格式错误: {sample.shape if isinstance(sample, np.ndarray) else type(sample)}")
                        return False
                print(f"成功导入 {len(self.samples)} 个样本")
                return True
            else:
                return False
                
        except Exception as e:
            print(e)
            return False
    
    def export_samples(self, file_path: str) -> bool:
        if len(self.samples) == 0:
            return False
        try:
            with open(file_path, 'wb') as f:
                pickle.dump(self.samples, f)
            return True
        except Exception as e:
            print(e)
            return False
    
    def add_sample(self, sample: np.ndarray) -> bool:
        if sample.shape == (self.grid_size, self.grid_size, self.grid_size):
            self.samples.append(sample.astype(int))
            return True
        else:
            return False
    
    def _diffusion_step(self, grid: np.ndarray) -> np.ndarray:
        new_grid = grid.copy().astype(float)
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                for k in range(1, self.grid_size-1):
                    neighbors_sum = (
                        grid[i-1, j, k] + grid[i+1, j, k] + 
                        grid[i, j-1, k] + grid[i, j+1, k] + 
                        grid[i, j, k-1] + grid[i, j, k+1]
                    )
                    neighbor_avg = neighbors_sum / 6.0
                    diffusion = self.diffusion_rate * (neighbor_avg - grid[i, j, k])
                    new_grid[i, j, k] = grid[i, j, k] + diffusion
        
        return new_grid.astype(int)
    
    def _calculate_similarity(self, grid1: np.ndarray, grid2: np.ndarray) -> float:
        diff = np.abs(grid1 - grid2)
        max_possible_diff = np.max([np.max(grid1), np.max(grid2)]) - np.min([np.min(grid1), np.min(grid2)])
        similarity = 1.0 - np.mean(diff) / max_possible_diff if max_possible_diff > 0 else 1.0
        return max(0.0, similarity)
    
    def generate(self, target_similarity: float = 0.7, max_iterations: int = 1000) -> Optional[np.ndarray]:
        if len(self.samples) == 0:
            print("错误: 没有样本数据")
            return None
        start_time = time.time()

        initial_sample = self.samples[np.random.randint(0, len(self.samples))]
        current_grid = initial_sample.copy()
        best_grid = current_grid.copy()
        best_similarity = 0.0
        for iteration in range(max_iterations):
            current_grid = self._diffusion_step(current_grid)
            similarities = []
            for sample in self.samples:
                similarity = self._calculate_similarity(current_grid, sample)
                similarities.append(similarity)
            avg_similarity = np.mean(similarities)
            if avg_similarity > best_similarity:
                best_similarity = avg_similarity
                best_grid = current_grid.copy()
            if iteration % 100 == 0:
                print(f"迭代 {iteration}: 相似度 = {avg_similarity:.3f}")
            if avg_similarity >= target_similarity:
                break
        return best_grid
    
    def set_diffusion_parameters(self, rate: float = None, iterations: int = None):
        if rate is not None:
            self.diffusion_rate = max(0.01, min(1.0, rate))
        if iterations is not None:
            self.iterations = max(10, iterations)

if __name__ == "__main__":
    pass
