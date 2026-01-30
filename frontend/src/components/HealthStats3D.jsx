import React, { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import { Text, Float } from '@react-three/drei';
import * as THREE from 'three';

const DNAHelix = (props) => {
    const group = useRef();

    // Create DNA structure
    const count = 20;
    const radius = 1;
    const height = 4;

    const particles = useMemo(() => {
        const temp = [];
        for (let i = 0; i < count; i++) {
            const t = i / count;
            const angle = t * Math.PI * 4;
            const y = (t - 0.5) * height;

            // Strand 1
            temp.push({ position: [Math.cos(angle) * radius, y, Math.sin(angle) * radius], color: '#00ffff' });
            // Strand 2
            temp.push({ position: [Math.cos(angle + Math.PI) * radius, y, Math.sin(angle + Math.PI) * radius], color: '#ff00aa' });
            // Connector
            if (i % 2 === 0) {
                temp.push({
                    isConnector: true,
                    start: [Math.cos(angle) * radius, y, Math.sin(angle) * radius],
                    end: [Math.cos(angle + Math.PI) * radius, y, Math.sin(angle + Math.PI) * radius]
                });
            }
        }
        return temp;
    }, []);

    useFrame((state) => {
        group.current.rotation.y += 0.01;
        group.current.position.y = Math.sin(state.clock.elapsedTime * 0.5) * 0.2;
    });

    return (
        <group ref={group} {...props}>
            {particles.map((p, i) => (
                p.isConnector ? (
                    <mesh key={i} position={[(p.start[0] + p.end[0]) / 2, p.start[1], (p.start[2] + p.end[2]) / 2]}
                        rotation={[0, Math.atan2(p.end[2] - p.start[2], p.end[0] - p.start[0]), 0]}>
                        <boxGeometry args={[radius * 2, 0.05, 0.05]} />
                        <meshBasicMaterial color="#ffffff" transparent opacity={0.3} />
                    </mesh>
                ) : (
                    <mesh key={i} position={p.position}>
                        <sphereGeometry args={[0.15, 16, 16]} />
                        <meshStandardMaterial color={p.color} emissive={p.color} emissiveIntensity={0.5} />
                    </mesh>
                )
            ))}
        </group>
    );
};

const HeartBeat = (props) => {
    const group = useRef();
    const mesh = useRef();

    useFrame((state) => {
        const t = state.clock.elapsedTime;
        // Heartbeat pulse effect
        const scale = 1 + Math.pow(Math.sin(t * 3), 63) * 0.3; // Sharp beat
        mesh.current.scale.set(scale, scale, scale);
    });

    return (
        <group ref={group} {...props}>
            <mesh ref={mesh}>
                <octahedronGeometry args={[0.8, 0]} />
                <meshStandardMaterial color="#ff0055" emissive="#ff0000" emissiveIntensity={1} wireframe />
            </mesh>
            <Text position={[0, -1.5, 0]} fontSize={0.3} color="#ff0055">
                72 BPM
            </Text>
        </group>
    );
};

export { DNAHelix, HeartBeat };
