-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 27-04-2026 a las 01:24:31
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `colegio`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `resultados_test`
--

CREATE TABLE `resultados_test` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `intento_id` bigint(20) UNSIGNED NOT NULL,
  `tiene_puntuacion_global` tinyint(1) NOT NULL DEFAULT 0,
  `puntuacion_global` decimal(8,2) DEFAULT NULL,
  `es_valido` tinyint(1) NOT NULL DEFAULT 1,
  `porcentaje_respondido` decimal(5,2) DEFAULT NULL,
  `motivo_invalidez` text DEFAULT NULL,
  `resumen_interpretacion` text DEFAULT NULL,
  `recomendaciones` text DEFAULT NULL,
  `observaciones` text DEFAULT NULL,
  `json_validacion` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`json_validacion`)),
  `json_completo` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`json_completo`)),
  `creado_en` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `resultados_test`
--

INSERT INTO `resultados_test` (`id`, `intento_id`, `tiene_puntuacion_global`, `puntuacion_global`, `es_valido`, `porcentaje_respondido`, `motivo_invalidez`, `resumen_interpretacion`, `recomendaciones`, `observaciones`, `json_validacion`, `json_completo`, `creado_en`) VALUES
(1, 1, 0, NULL, 1, 100.00, NULL, 'Atención: Baja (22 puntos) | Claridad: Adecuada (26 puntos) | Reparación: Adecuada (29 puntos)', 'Conviene trabajar en la identificación y expresión consciente de emociones.\nLa claridad emocional se encuentra en un rango adecuado.\nLa reparación emocional se encuentra en un rango adecuado.', NULL, '{\"items_esperados\":24,\"items_respondidos\":24,\"sexo_usuario\":\"mujer\"}', '{\"test\":\"TMMS24\",\"sexo_baremo\":\"mujer\",\"dimensiones\":{\"ATENCION\":{\"dimension_id\":1,\"puntuacion_directa\":22,\"nivel\":\"Baja\",\"interpretacion\":\"Debe mejorar su atenci\\u00f3n: presta poca atenci\\u00f3n.\",\"recomendacion\":\"Conviene trabajar en la identificaci\\u00f3n y expresi\\u00f3n consciente de emociones.\"},\"CLARIDAD\":{\"dimension_id\":2,\"puntuacion_directa\":26,\"nivel\":\"Adecuada\",\"interpretacion\":\"Adecuada claridad emocional.\",\"recomendacion\":\"La claridad emocional se encuentra en un rango adecuado.\"},\"REPARACION\":{\"dimension_id\":3,\"puntuacion_directa\":29,\"nivel\":\"Adecuada\",\"interpretacion\":\"Adecuada reparaci\\u00f3n emocional.\",\"recomendacion\":\"La reparaci\\u00f3n emocional se encuentra en un rango adecuado.\"}}}', '2026-04-26 16:03:21'),
(2, 2, 0, NULL, 1, 100.00, NULL, 'En la mayoría de tus respuestas se repitió con más frecuencia la opción A. Esto indica que, en muchas preguntas, te identificaste más con la primera alternativa que ofrecía el cuestionario. Este resultado resume la forma general en que respondiste el cuestionario y sirve como una orientación inicial para comentar tus respuestas con mayor claridad.', 'Este reporte puede usarse como apoyo para conversar sobre tus respuestas con un orientador, docente o profesional que acompañe tu proceso.', 'Resultado final del HSPQ con lenguaje simplificado para devolución.', '{\"items_esperados\":140,\"items_respondidos\":140}', '{\"test\":\"HSPQ\",\"conteo_respuestas\":{\"A\":53,\"B\":52,\"C\":35},\"porcentajes\":{\"A\":37.86,\"B\":37.14,\"C\":25},\"alternativa_dominante\":\"A\",\"mensaje_principal\":\"En la mayor\\u00eda de tus respuestas se repiti\\u00f3 con m\\u00e1s frecuencia la opci\\u00f3n A.\",\"analisis_general\":\"Esto indica que, en muchas preguntas, te identificaste m\\u00e1s con la primera alternativa que ofrec\\u00eda el cuestionario.\",\"analisis_cierre\":\"Este resultado resume la forma general en que respondiste el cuestionario y sirve como una orientaci\\u00f3n inicial para comentar tus respuestas con mayor claridad.\",\"tiempo_total_segundos\":566,\"tiempo_total_formateado\":\"09m 26s\"}', '2026-04-26 16:12:07'),
(3, 3, 0, NULL, 1, 100.00, NULL, 'El resultado del IPPJ muestra un mayor peso relativo en Artística, Emprendedora, Realista. El perfil observado es A-E-R. Este resultado orienta la exploración de intereses, pero no reemplaza la entrevista ni la orientación profesional.', 'Se recomienda revisar este resultado junto con las respuestas abiertas del estudiante, sus preferencias declaradas, su trayectoria académica y la conversación con familia y asesor.', 'Resultado final del IPPJ con lectura RIASEC y apoyo para entrevista y devolución.', '{\"items_cerrados_esperados\":60,\"items_abiertos_esperados\":9,\"total_respuestas_registradas\":69}', '{\"test\":\"IPPJ\",\"dimensiones\":[{\"codigo\":\"A\",\"nombre\":\"Art\\u00edstica\",\"descripcion\":\"Inter\\u00e9s por crear, expresarse, imaginar y participar en actividades art\\u00edsticas o creativas.\",\"puntaje\":34,\"porcentaje\":68},{\"codigo\":\"E\",\"nombre\":\"Emprendedora\",\"descripcion\":\"Inter\\u00e9s por liderar, persuadir, organizar acciones y tomar decisiones con otras personas.\",\"puntaje\":34,\"porcentaje\":68},{\"codigo\":\"R\",\"nombre\":\"Realista\",\"descripcion\":\"Inter\\u00e9s por actividades pr\\u00e1cticas, t\\u00e9cnicas, mec\\u00e1nicas y de uso de herramientas o equipos.\",\"puntaje\":33,\"porcentaje\":66},{\"codigo\":\"S\",\"nombre\":\"Social\",\"descripcion\":\"Inter\\u00e9s por ayudar, orientar, acompa\\u00f1ar y trabajar con otras personas.\",\"puntaje\":32,\"porcentaje\":64},{\"codigo\":\"I\",\"nombre\":\"Investigadora\",\"descripcion\":\"Inter\\u00e9s por analizar, observar, investigar, experimentar y comprender fen\\u00f3menos.\",\"puntaje\":30,\"porcentaje\":60},{\"codigo\":\"C\",\"nombre\":\"Convencional\",\"descripcion\":\"Inter\\u00e9s por el orden, la planificaci\\u00f3n, el seguimiento de normas y el trabajo estructurado.\",\"puntaje\":29,\"porcentaje\":58}],\"perfil_riasec\":\"A-E-R\",\"areas_dominantes\":[{\"codigo\":\"A\",\"nombre\":\"Art\\u00edstica\",\"descripcion\":\"Inter\\u00e9s por crear, expresarse, imaginar y participar en actividades art\\u00edsticas o creativas.\",\"puntaje\":34,\"porcentaje\":68},{\"codigo\":\"E\",\"nombre\":\"Emprendedora\",\"descripcion\":\"Inter\\u00e9s por liderar, persuadir, organizar acciones y tomar decisiones con otras personas.\",\"puntaje\":34,\"porcentaje\":68},{\"codigo\":\"R\",\"nombre\":\"Realista\",\"descripcion\":\"Inter\\u00e9s por actividades pr\\u00e1cticas, t\\u00e9cnicas, mec\\u00e1nicas y de uso de herramientas o equipos.\",\"puntaje\":33,\"porcentaje\":66}],\"lectura_estudiante\":[\"Tus \\u00e1reas de inter\\u00e9s m\\u00e1s altas en este momento son: Art\\u00edstica, Emprendedora, Realista.\",\"Esto no define una sola carrera, pero s\\u00ed muestra qu\\u00e9 tipos de actividades y entornos podr\\u00edan resultarte m\\u00e1s atractivos.\",\"El perfil A-E-R sirve como una gu\\u00eda inicial para conversar sobre tus intereses, gustos y posibles caminos de exploraci\\u00f3n.\"],\"lectura_familia\":[\"Este resultado no debe leerse como una decisi\\u00f3n definitiva sobre el futuro del estudiante.\",\"Sirve m\\u00e1s bien para identificar \\u00e1reas que despiertan mayor inter\\u00e9s y que conviene explorar con mayor profundidad.\",\"Las respuestas abiertas y la historia personal del estudiante deben considerarse junto al perfil obtenido.\"],\"apoyo_asesor\":[\"Perfil dominante observado: A-E-R.\",\"\\u00c1reas predominantes: Art\\u00edstica, Emprendedora, Realista.\",\"Conviene contrastar el perfil con las profesiones que el estudiante declar\\u00f3 como m\\u00e1s y menos preferidas.\",\"Tambi\\u00e9n conviene revisar la coherencia entre las respuestas abiertas, el rendimiento acad\\u00e9mico y las oportunidades reales de exploraci\\u00f3n.\"],\"preguntas_abiertas\":[{\"item\":61,\"pregunta\":\"\\u00bfCu\\u00e1les son tus tres profesiones de mayor preferencia? Escr\\u00edbelas en orden de preferencia.\",\"respuesta\":\"Ingenier\\u00eda de Sistemas\\r\\nGastronom\\u00eda\\r\\nCiencias Sociales\"},{\"item\":62,\"pregunta\":\"\\u00bfCu\\u00e1les son las tres profesiones de menor preferencia? Escr\\u00edbelas en orden.\",\"respuesta\":\"Bailarina\\r\\nIngenier\\u00eda Industrial\\r\\nTurismo\"},{\"item\":63,\"pregunta\":\"\\u00bfCu\\u00e1l es el nivel de estudios de tu madre?\",\"respuesta\":\"Nivel Primario\"},{\"item\":64,\"pregunta\":\"\\u00bfQu\\u00e9 profesi\\u00f3n ejerce tu madre?\",\"respuesta\":\"No tiene\"},{\"item\":65,\"pregunta\":\"\\u00bfCu\\u00e1l es el nivel de estudios de tu padre?\",\"respuesta\":\"Bachillerato\"},{\"item\":66,\"pregunta\":\"\\u00bfQu\\u00e9 profesi\\u00f3n ejerce tu padre?\",\"respuesta\":\"No tiene\"},{\"item\":67,\"pregunta\":\"\\u00bfQu\\u00e9 tipo de actividades realizas en tu tiempo libre? Escribe tres en orden de preferencia.\",\"respuesta\":\"Leer\\r\\nEscribir\\r\\nCrear manualidades\"},{\"item\":68,\"pregunta\":\"\\u00bfQu\\u00e9 es para ti el \\u00e9xito profesional? Escribe tres caracter\\u00edsticas de una persona que es exitosa en su vida laboral.\",\"respuesta\":\"Felicidad\\r\\nPerseverancia\\r\\nResponsabilidad\"},{\"item\":69,\"pregunta\":\"\\u00bfQu\\u00e9 tan importante es para ti lograr el \\u00e9xito en tus estudios y en tu vida laboral? \\u00bfPor qu\\u00e9?\",\"respuesta\":\"Para m\\u00ed es muy importante lograr el \\u00e9xito en mis estudios y en mi vida laboral, porque eso me permitir\\u00e1 tener mejores oportunidades en el futuro, cumplir mis metas personales y profesionales, y sentirme orgulloso del esfuerzo que hice.\"}],\"tiempo_total_segundos\":853,\"tiempo_total_formateado\":\"14m 13s\",\"analisis_global\":{\"congruencia\":null,\"consistencia\":null,\"diferenciacion\":null,\"intensidad\":null}}', '2026-04-26 16:16:54');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `resultados_test`
--
ALTER TABLE `resultados_test`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_restest_intento` (`intento_id`),
  ADD KEY `idx_restest_valido` (`es_valido`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `resultados_test`
--
ALTER TABLE `resultados_test`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `resultados_test`
--
ALTER TABLE `resultados_test`
  ADD CONSTRAINT `resultados_test_intento_id_foreign` FOREIGN KEY (`intento_id`) REFERENCES `intentos_test` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
