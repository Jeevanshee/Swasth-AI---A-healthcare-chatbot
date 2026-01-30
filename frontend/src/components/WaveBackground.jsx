import React, { useMemo, useRef } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import * as THREE from 'three';

const WavePoints = () => {
    const pointsRef = useRef();

    // Grid parameters
    const count = 60; // Reduced from 100 to improve performance
    const sep = 4; // Increased separation to cover similar area

    // Generate particles
    const particles = useMemo(() => {
        const positions = [];
        for (let xi = 0; xi < count; xi++) {
            for (let zi = 0; zi < count; zi++) {
                let x = sep * (xi - count / 2);
                let z = sep * (zi - count / 2);
                let y = 0;
                positions.push(x, y, z);
            }
        }
        return new Float32Array(positions);
    }, [count, sep]);

    useFrame((state) => {
        const t = state.clock.getElapsedTime();
        const positions = pointsRef.current.geometry.attributes.position.array;

        let i = 0;
        for (let xi = 0; xi < count; xi++) {
            for (let zi = 0; zi < count; zi++) {
                const x = sep * (xi - count / 2);
                const z = sep * (zi - count / 2);

                // Wave equation
                positions[i + 1] = Math.sin(x / 10 + t) * 5 + Math.sin(z / 10 + t) * 5;
                i += 3;
            }
        }
        pointsRef.current.geometry.attributes.position.needsUpdate = true;
    });

    return (
        <points ref={pointsRef}>
            <bufferGeometry>
                <bufferAttribute
                    attach="attributes-position"
                    array={particles}
                    count={particles.length / 3}
                    itemSize={3}
                />
            </bufferGeometry>
            <pointsMaterial
                attach="material"
                size={0.25}
                color="#00f3ff"
                sizeAttenuation
                transparent={false}
                opacity={0.8}
            />
        </points>
    );
};

const WaveBackground = () => {
    return (
        <div className="fixed inset-0 pointer-events-none z-0 opacity-40">
            <Canvas
                camera={{ position: [0, 50, 100], fov: 45 }}
                gl={{ antialias: true }}
            >
                <color attach="background" args={['#050510']} />
                <WavePoints />
            </Canvas>
        </div>
    );
};

export default WaveBackground;
