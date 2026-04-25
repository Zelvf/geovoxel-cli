# 🧊 GeoVoxel CLI: Computational Geometry & Mesh Analyzer

A high-performance computational geometry tool designed for analyzing, voxelizing, and slicing 3D CAD models (.STL, .OBJ). Built for mechanical engineers, 3D printing technicians, and spatial data scientists.

---

### 🔬 Technical Implementation
Unlike surface-level 3D viewers, this tool performs deep topological analysis on 3D meshes using the `trimesh` library. It transitions 3D data from continuous vector boundaries into discrete mathematical matrices.

*   **Topological Integrity:** Evaluates if a mesh is Manifold (watertight), a critical requirement for 3D printing (Additive Manufacturing) and fluid dynamics simulations.
*   **Mass Properties:** Computes exact volume, bounding box extents, and the Center of Mass for complex arbitrary shapes.
*   **Voxelization Engine:** Converts polygonal surfaces into a 3D binary grid (voxels) at a user-defined pitch, enabling spatial occupancy analysis.
*   **Planar Slicing:** Computes the mathematical intersection of the 3D mesh against a 2D plane (Z-height), extracting geometric entities for cross-sectional profiling.

### 🛠️ Core Engineering Stack
*   **Computational Geometry:** Trimesh
*   **Matrix Mathematics:** NumPy
*   **Language:** Python 3.x
*   **Domain:** CAD/CAM, Additive Manufacturing, Computational Physics

---

### 🚀 Usage

#### Prerequisites
```bash
pip install trimesh numpy scipy
```

#### Run Topological Analysis
Point the analyzer at any 3D model:
```bash
python geovoxel.py model.stl
```

#### Advanced Execution (Voxel Pitch & Slicing)
Customize the voxel resolution and calculate a cross-section at a specific Z-height:
```bash
python geovoxel.py engine_block.obj --voxel-pitch 0.5 --slice-z 15.0
```

---
<p align="center">
  <sub>Part of the <b>zelvf</b> Internal Tooling Library. 🧊 ⚙️ 📐</sub>
</p>