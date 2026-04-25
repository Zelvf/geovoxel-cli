import trimesh
import numpy as np
import argparse
import sys
import os

class GeoVoxelAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.mesh = None

    def load_mesh(self):
        print(f"📥 Loading Mesh: {os.path.basename(self.file_path)}")
        try:
            self.mesh = trimesh.load(self.file_path, force='mesh')
            if self.mesh.is_empty:
                print("❌ Error: Mesh is empty.")
                return False
            print(f"✅ Mesh loaded: {len(self.mesh.faces)} faces, {len(self.mesh.vertices)} vertices.")
            return True
        except Exception as e:
            print(f"❌ Failed to load mesh: {e}")
            return False

    def analyze_topology(self):
        print("\n🔬 Topological Analysis:")
        print("-" * 30)
        is_watertight = self.mesh.is_watertight
        print(f"💧 Watertight (Manifold): {'Yes' if is_watertight else 'No (Has holes)'}")
        
        if is_watertight:
            print(f"📦 Volume: {self.mesh.volume:.4f} cubic units")
            print(f"⚖️ Center of Mass: {np.round(self.mesh.center_mass, 4)}")
        
        print(f"📏 Bounding Box extents: {np.round(self.mesh.extents, 4)} units")
        print(f"📐 Euler Number: {self.mesh.euler_number}")

    def voxelize(self, pitch=0.5):
        print(f"\n🧱 Voxelizing mesh with pitch = {pitch}...")
        try:
            voxelized = self.mesh.voxelized(pitch=pitch)
            print(f"✅ Voxel matrix generated. Grid shape: {voxelized.shape}")
            print(f"🧊 Filled voxels: {voxelized.filled_count}")
            return voxelized
        except Exception as e:
            print(f"⚠️ Voxelization failed (mesh might not be watertight): {e}")
            return None

    def slice_mesh(self, z_height=0.0):
        print(f"\n🔪 Slicing mesh at Z = {z_height}...")
        try:
            # Get a cross section of the mesh at the specified Z height
            slice_2d = self.mesh.section(plane_origin=[0, 0, z_height], plane_normal=[0, 0, 1])
            if slice_2d is None:
                print("❌ Slice plane did not intersect the mesh.")
            else:
                print(f"✅ Slice successful. Generated 2D profile with {len(slice_2d.entities)} geometric entities.")
        except Exception as e:
            print(f"⚠️ Slicing failed: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GeoVoxel CLI - Computational Geometry & Mesh Analysis")
    parser.add_argument("file", help="Path to 3D CAD model (.stl, .obj, .ply)")
    parser.add_argument("--voxel-pitch", type=float, default=1.0, help="Resolution for voxel grid")
    parser.add_argument("--slice-z", type=float, default=0.0, help="Z-height to compute cross-section")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.file):
        print(f"❌ File not found: {args.file}")
        sys.exit(1)
        
    analyzer = GeoVoxelAnalyzer(args.file)
    if analyzer.load_mesh():
        analyzer.analyze_topology()
        analyzer.voxelize(pitch=args.voxel_pitch)
        analyzer.slice_mesh(z_height=args.slice_z)
