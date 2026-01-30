
import React, { useRef, useState } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, PerspectiveCamera, Float, ContactShadows, Environment, Stars } from '@react-three/drei';
import * as THREE from 'three';

const RobotModel = (props) => {
  const group = useRef();
  const headRef = useRef();
  const leftArmRef = useRef();
  const rightArmRef = useRef();

  const [hovered, setHover] = useState(false);

  // Animation loop
  useFrame((state) => {
    const t = state.clock.getElapsedTime();

    // Floating Body
    group.current.position.y = Math.sin(t) * 0.1;

    // Head Bobbing
    headRef.current.position.y = 1.5 + Math.sin(t * 1.5) * 0.05;
    headRef.current.rotation.y = Math.sin(t * 0.5) * 0.05;
    headRef.current.rotation.z = Math.sin(t * 1.0) * 0.02;

    // Arm Animation (Wave on hover)
    if (hovered) {
      rightArmRef.current.rotation.z = THREE.MathUtils.lerp(rightArmRef.current.rotation.z, Math.cos(t * 15) * 0.5 + 2.5, 0.1);
      headRef.current.rotation.y = THREE.MathUtils.lerp(headRef.current.rotation.y, 0.2, 0.1);
    } else {
      rightArmRef.current.rotation.z = THREE.MathUtils.lerp(rightArmRef.current.rotation.z, Math.sin(t * 2) * 0.1 + 0.1, 0.05);
    }
  });

  // Premium Neon Material
  const material = new THREE.MeshPhysicalMaterial({
    color: '#ff00aa',
    roughness: 0.2,
    metalness: 0.1,
    clearcoat: 1,
    clearcoatRoughness: 0.1,
    transmission: 0.2,
    emissive: '#ff00aa',
    emissiveIntensity: 0.8,
  });

  const darkGlassMaterial = new THREE.MeshPhysicalMaterial({
    color: '#000000',
    roughness: 0.0,
    metalness: 1.0,
    clearcoat: 1.0,
  });

  const glowMaterial = new THREE.MeshBasicMaterial({ color: '#00ffff' });
  const smileMaterial = new THREE.MeshBasicMaterial({ color: '#00ffff' });

  return (
    <group ref={group} {...props} dispose={null}
      onPointerOver={() => setHover(true)}
      onPointerOut={() => setHover(false)}>

      {/* Head Group */}
      <group ref={headRef} position={[0, 1.5, 0]}>
        {/* Main Head Shape (Rounded Cube - Cuter) */}
        <mesh position={[0, 0, 0]}>
          <boxGeometry args={[1.3, 1.1, 1]} />
          <primitive object={material} />
        </mesh>

        {/* Face Screen (Glassy) */}
        <mesh position={[0, 0, 0.51]}>
          <planeGeometry args={[1.0, 0.8]} />
          <primitive object={darkGlassMaterial} />
        </mesh>

        {/* Eyes (Larger = Cuter) */}
        <mesh position={[-0.3, 0.15, 0.52]}>
          <capsuleGeometry args={[0.12, 0.25, 4, 8]} />
          <primitive object={glowMaterial} />
        </mesh>
        <mesh position={[0.3, 0.15, 0.52]}>
          <capsuleGeometry args={[0.12, 0.25, 4, 8]} />
          <primitive object={glowMaterial} />
        </mesh>

        {/* Mouth (Smile on Hover) */}
        <group position={[0, -0.25, 0.52]}>
          {/* Happy Smile */}
          <mesh visible={hovered} rotation={[0, 0, Math.PI]}>
            <torusGeometry args={[0.2, 0.04, 16, 32, Math.PI]} />
            <primitive object={smileMaterial} />
          </mesh>
          {/* Neutral Line */}
          <mesh visible={!hovered}>
            <capsuleGeometry args={[0.04, 0.25, 4, 8]} rotation={[0, 0, Math.PI / 2]} />
            <primitive object={smileMaterial} />
          </mesh>
        </group>

        {/* Antenna - Bobble */}
        <mesh position={[0, 0.6, 0]}>
          <cylinderGeometry args={[0.02, 0.02, 0.5]} />
          <meshStandardMaterial color="#888" />
        </mesh>
        <mesh position={[0, 0.9, 0]}>
          <sphereGeometry args={[0.15]} />
          <meshStandardMaterial color="#00ffff" emissive="#00ffff" emissiveIntensity={2} toneMapped={false} />
        </mesh>

        {/* Headphones/Ears details */}
        <mesh position={[0.7, 0, 0]}>
          <cylinderGeometry args={[0.2, 0.2, 0.2, 32]} rotation={[0, 0, Math.PI / 2]} />
          <primitive object={material} />
        </mesh>
        <mesh position={[-0.7, 0, 0]}>
          <cylinderGeometry args={[0.2, 0.2, 0.2, 32]} rotation={[0, 0, Math.PI / 2]} />
          <primitive object={material} />
        </mesh>

      </group>

      {/* Body (Smaller = Cuter) */}
      <mesh position={[0, 0.3, 0]}>
        <cylinderGeometry args={[0.5, 0.6, 1.0, 32]} />
        <primitive object={material} />
      </mesh>

      {/* Chest Screen */}
      <mesh position={[0, 0.3, 0.51]} rotation={[0, 0, 0]}>
        <planeGeometry args={[0.4, 0.3]} />
        <primitive object={darkGlassMaterial} />
      </mesh>

      {/* Arms */}
      <group ref={leftArmRef} position={[-0.7, 0.7, 0]}>
        <mesh position={[0, -0.4, 0]}>
          <capsuleGeometry args={[0.12, 0.7, 4, 8]} />
          <primitive object={material} />
        </mesh>
      </group>

      <group ref={rightArmRef} position={[0.7, 0.7, 0]}>
        <mesh position={[0, -0.4, 0]}>
          <capsuleGeometry args={[0.12, 0.7, 4, 8]} />
          <primitive object={material} />
        </mesh>
      </group>

      {/* Legs */}
      <mesh position={[-0.3, -0.5, 0]}>
        <capsuleGeometry args={[0.15, 0.6, 4, 8]} />
        <primitive object={material} />
      </mesh>
      <mesh position={[0.3, -0.5, 0]}>
        <capsuleGeometry args={[0.15, 0.6, 4, 8]} />
        <primitive object={material} />
      </mesh>

    </group>
  );
};

const ProceduralRobot = () => {
  return (
    <div className="w-full h-full min-h-[500px]">
      <Canvas>
        {/* Camera */}
        <PerspectiveCamera makeDefault position={[0, 1, 6]} fov={45} />

        {/* Environment for Realistic Reflections */}
        <Environment preset="city" />

        {/* Lights */}
        <ambientLight intensity={0.2} />
        <pointLight position={[5, 5, 5]} intensity={2} color="#00f3ff" distance={20} />
        <pointLight position={[-5, 5, -5]} intensity={2} color="#ff00ff" distance={20} />
        <spotLight position={[0, 10, 2]} angle={0.5} penumbra={1} intensity={3} color="#ffffff" castShadow />

        {/* Robot */}
        <Float speed={3} rotationIntensity={0.2} floatIntensity={0.5} floatingRange={[0, 0.2]}>
          <RobotModel scale={1.3} position={[0, -0.5, 0]} />
        </Float>

        {/* Shadows */}
        <ContactShadows position={[0, -2, 0]} opacity={0.6} scale={15} blur={1.5} far={4} color="#000" />

        {/* Enhanced OrbitControls - Full rotation enabled */}
        <OrbitControls
          enableZoom={true}
          enablePan={true}
          minDistance={3}
          maxDistance={10}
          minPolarAngle={0}
          maxPolarAngle={Math.PI}
          autoRotate={true}
          autoRotateSpeed={2}
        />
      </Canvas>
    </div>
  );
};

export { RobotModel };
export default ProceduralRobot;

