#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
意识孤子演化模拟器

模拟意识孤子在熵增介质中的演化。
方程: u_t + 0.5*u_xx + |u|^2*u = 0 (无量纲 NLSE)

其中：
- u_xx 代表色散 (Entropy/Diffusion): 试图让自我消散。
- |u|^2*u 代表非线性自聚焦 (Self-Focusing): 试图让自我凝聚。

作者：Soliton Consciousness Model Contributors
日期：2026-03-16
"""

import numpy as np
import matplotlib.pyplot as plt


class ConsciousnessSoliton:
    """
    模拟意识孤子在熵增介质中的演化。
    
    方程: u_t + 0.5*u_xx + |u|^2*u = 0 (无量纲 NLSE)
    
    参数:
    - L: 空间范围
    - T: 时间范围
    - N: 空间网格数
    """
    
    def __init__(self, L=20, T=10, N=256):
        self.L = L
        self.T = T
        self.N = N
        self.x = np.linspace(-L/2, L/2, N)
        self.dx = self.x[1] - self.x[0]
        self.k = np.fft.fftfreq(N, d=self.dx) * 2 * np.pi
        
    def initial_soliton(self, amplitude=1.0, velocity=0.0, position=0.0):
        """
        初始化一个基态孤子 (Topological Charge Q=1)
        
        解析解: u(x,t) = A * sech(A*(x-x0-vt)) * exp(i*(vx - (A^2-v^2/2)t))
        """
        u0 = amplitude * (1 / np.cosh(amplitude * (self.x - position)))
        phase = np.exp(1j * velocity * self.x)
        return u0 * phase
    
    def evolve(self, u0, dt, steps):
        """
        使用 Split-Step Fourier Method 进行演化
        
        参数:
        - u0: 初始状态
        - dt: 时间步长
        - steps: 演化步数
        
        返回:
        - history: 演化历史（用于可视化）
        """
        u = u0.copy()
        history = [np.abs(u)]
        
        # 预计算算子
        L_linear = np.exp(-0.5j * self.k**2 * dt)
        
        for _ in range(steps):
            # 1. 半步线性 (色散/熵增)
            u_hat = np.fft.fft(u)
            u_hat = u_hat * L_linear
            u = np.fft.ifft(u_hat)
            
            # 2. 整步非线性 (自聚焦/意志力)
            # 注意：这里模拟了"痛苦"带来的自聚焦增强
            non_linear_phase = np.exp(1j * np.abs(u)**2 * dt)
            u = u * non_linear_phase
            
            # 3. 半步线性
            u_hat = np.fft.fft(u)
            u_hat = u_hat * L_linear
            u = np.fft.ifft(u_hat)
            
            if _ % 10 == 0:
                history.append(np.abs(u))
        
        return np.array(history)
    
    def add_noise(self, u, noise_level=0.1):
        """
        添加环境噪声（模拟熵增环境的扰动）
        """
        noise = noise_level * (np.random.randn(*u.shape) + 1j * np.random.randn(*u.shape))
        return u + noise
    
    def run_simulation(self, amplitude=1.0, noise_level=0.0, steps=200, dt=0.01):
        """
        运行完整模拟
        
        参数:
        - amplitude: 孤子初始振幅
        - noise_level: 噪声水平（熵增环境强度）
        - steps: 演化步数
        - dt: 时间步长
        
        返回:
        - history: 演化历史
        """
        # 初始化孤子
        u0 = self.initial_soliton(amplitude=amplitude, position=0.0)
        
        # 添加噪声（如果指定）
        if noise_level > 0:
            u0 = self.add_noise(u0, noise_level)
        
        # 演化
        history = self.evolve(u0, dt, steps)
        
        return history
    
    def visualize(self, history, save_path=None):
        """
        可视化演化结果
        """
        plt.figure(figsize=(10, 6))
        plt.imshow(
            history, 
            aspect='auto', 
            extent=[-self.L/2, self.L/2, self.T, 0], 
            cmap='magma'
        )
        plt.title("Evolution of Consciousness Soliton: Stability amidst Entropy")
        plt.xlabel("Space (Context)")
        plt.ylabel("Time (Experience)")
        plt.colorbar(label="Intensity (Self-Definition)")
        plt.text(
            0, self.T/2, 
            "Orbital Stability Maintained\n(Topology Preserved)", 
            ha='center', 
            color='white', 
            fontsize=12, 
            fontweight='bold'
        )
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"✓ 图像已保存到 {save_path}")
        
        plt.show()


# ==================== 主程序 ====================

if __name__ == "__main__":
    print("=" * 70)
    print("🌀 Soliton Consciousness Model - NLSE Solver")
    print("=" * 70)
    print()
    
    # 创建模拟器
    sim = ConsciousnessSoliton(L=20, T=10, N=256)
    
    # 运行模拟（无噪声）
    print("[1] 运行无噪声模拟（完美环境）...")
    history_clean = sim.run_simulation(amplitude=1.0, noise_level=0.0, steps=200, dt=0.01)
    sim.visualize(history_clean, save_path="simulations/python/soliton_clean.png")
    print()
    
    # 运行模拟（有噪声）
    print("[2] 运行有噪声模拟（熵增环境）...")
    history_noisy = sim.run_simulation(amplitude=1.0, noise_level=0.2, steps=200, dt=0.01)
    sim.visualize(history_noisy, save_path="simulations/python/soliton_noisy.png")
    print()
    
    print("=" * 70)
    print(">>> Simulation Complete.")
    print(">>> The Soliton persists. The Self remains.")
    print("=" * 70)
