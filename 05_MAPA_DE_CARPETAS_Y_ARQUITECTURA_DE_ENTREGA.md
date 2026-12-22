# 📁 Mapa Maestro de Carpetas y Arquitectura de Entrega: Marinera Power

> **Cliente / Marca:** Marinera Power (Gianina Perez)  
> **Auditor & Operaciones:** Carlos Carbajal  
> **Fecha de Actualización:** 18 de Noviembre de 2026  
> **Estado:** 100% Homogeneizado, Blindado con Watermark y Separado en Ambientes Comercial y de Ingeniería.

---

## 🗺️ 1. Diagrama de Flujo y Separación de Entornos

```mermaid
flowchart TD
    subgraph Origen["1. Entrada de la Clienta"]
        OrigDrive["📁 Fotos catalogo Marinera Power (Originales Celular)"]
    end

    subgraph Pipeline["2. Pipeline de Producción & Ingeniería (Interno Carlos)"]
        Raw["📁 _1_RAW_GEMINI (Generaciones Crudas IA)"]
        QA["📁 _2_MESA_REVISION_CARLOS (Mesa de Control QA)"]
        CorrV2["📁 _3_FOTOS_CORREGIDAS_V2 (Limpias)"]
        CorrV2WM["📁 _3_FOTOS_CORREGIDAS_V2_CON_WATERMARK (Lote 97)"]
        Boveda["📁 _BOVEDA_HISTORIAL_BACKUP (Logs, Notebooks, Pruebas Refinadas)"]
    end

    subgraph Entregables["3. Entregables Finales"]
        CatWM["📁 Catálogo Final Marinera Power con Watermark (769 Fotos Protegidas)"]
        CatMaster["📁 Catálogo Final Aprobado — Marinera Power (Bóveda Limpia HD Sin Marca)"]
        SheetCliente["📊 Catálogo Final Entregable (Watermark 100)"]
    end

    OrigDrive --> Raw --> QA
    QA --> CorrV2 --> CorrV2WM
    CorrV2WM --> CatWM
    CorrV2 --> CatMaster
    CatWM --> SheetCliente
    QA -.-> Boveda
```

---

## 📂 2. Relación Exhaustiva de Carpetas en Google Drive

### A. Carpetas Comerciales de Entrega al Cliente

#### 1. [Catálogo Final Marinera Power con Watermark](https://drive.google.com/drive/folders/17ekozkHjum40skaIBYrG-8inNJk8POP2)
* **ID en Drive:** `17ekozkHjum40skaIBYrG-8inNJk8POP2`
* **Acceso / Permiso:** Gianina Perez (`marinerapower@gmail.com`) + Carlos Carbajal.
* **¿Para qué se utiliza?**  
  Es la **carpeta oficial principal de entrega para revisión del cliente**. Todo su contenido está protegido con la marca de agua `@marinerapower` y organizado de forma comercial limpia en 3 familias principales:
  * 📁 `Para ella/` (Blusas elegantes, faldas profesionales, faldas de ensayo, trajes completos de marinera, enagues, accesorios y mantos).
  * 📁 `Para él/` (Camisas de marinera, sombreros, escapularios, fajas, poncho).
  * 📁 `Para ensayos/` (Cintas para dedos, polos de ensayo, medias antideslizantes).
* **Estado Actual:** 100% libre de archivos técnicos. Los notebooks y carpetas de pruebas fueron movidos al resguardo.

#### 2. [Catálogo Final Aprobado — Marinera Power](https://drive.google.com/drive/folders/1R4sjNWRuh1N_go2SFH3Ld-cM1ql9UZW3) (`_3_CATALOGO_FINAL_APROBADO`)
* **ID en Drive:** `1R4sjNWRuh1N_go2SFH3Ld-cM1ql9UZW3`
* **Acceso / Permiso:** Carlos Carbajal (Propietario).
* **¿Para qué se utiliza?**  
  Es la **Bóveda Master de Alta Definición Limpia (Sin Marca de Agua)**. Contiene los 672 archivos originales y las versiones PRO aprobadas sin sellos. Está reservada para la entrega comercial definitiva (para e-commerce oficial, imprenta o redes sociales) una vez que el cliente apruebe y cancele la entrega.
* **Estado Actual:** 100% saneada. Los archivos CSV de trazabilidad fueron movidos a la bóveda técnica.

---

### B. Carpetas de Ingeniería, Calidad y Procesamiento (Uso Interno)

#### 3. [_BOVEDA_HISTORIAL_BACKUP](https://drive.google.com/drive/folders/12rY_ToZQcvcdrgt1wKo_8DbPL-xso6cN)
* **ID en Drive:** `12rY_ToZQcvcdrgt1wKo_8DbPL-xso6cN`
* **¿Para qué se utiliza?**  
  Almacén de seguridad para no perder histórico ni prototipos. Contiene las pruebas iniciales de Canary Test y los scripts de arquitectura.
  * **Subcarpeta Clave de Resguardo:** `_LOGS_Y_PROTOTIPOS_WATERMARK_COLAB` (`1r4rUb7ZYZb5hOeyyYWbXf369DJuXiKhI`).
    * **Aquí se reubicaron todos los archivos técnicos:**
      1. 📁 `_4_FOTOS_REFINADAS_V3`: Las 12 pruebas técnicas de laboratorio (IDs 028, 030, 069, 086, 090, 157, 209, 401) de recorte vertical e isotrópico.
      2. 📜 `Colab_Pipeline_Dinamico_Sheets_V6.ipynb`
      3. 📜 `Colab_Pipeline_Triaje_Multietapa_V3.ipynb`
      4. 📜 `Colab_Ejecutor_Prompts_Quirurgicos_V2.ipynb`
      5. 📜 `Marinera_Power_Marca_de_Agua_ConWM.ipynb`
      6. 📜 `Marinera_Power_Marca_de_Agua_SinWM.ipynb`
      7. 📊 `auditoria_procesamiento.csv`
      8. 📊 `lista_watermark_96_aprobadas.csv`
      9. 📊 `lista_watermark_aprobadas_oficial.csv`

#### 4. [_3_FOTOS_CORREGIDAS_V2_CON_WATERMARK](https://drive.google.com/drive/folders/1V1n5XGilM8r8E_ZOey1EYrPSgs3sQpDF)
* **ID en Drive:** `1V1n5XGilM8r8E_ZOey1EYrPSgs3sQpDF`
* **¿Para qué se utiliza?**  
  Carpeta de pase a producción donde el pipeline de Google Colab depositó las **97 fotos corregidas con watermark** junto con su bitácora de auditoría (`auditoria_procesamiento_lote97.csv`). Sus archivos ya fueron replicados e integrados dentro de las carpetas de producto en el Catálogo Final.

#### 5. [_3_FOTOS_CORREGIDAS_V2](https://drive.google.com/drive/folders/16KUqOOfCBYFZkCykrjjfeIxSLKZjSdCd)
* **ID en Drive:** `16KUqOOfCBYFZkCykrjjfeIxSLKZjSdCd`
* **¿Para qué se utiliza?**  
  Misma salida del lote de 97 fotos corregidas, pero en su versión **limpia sin watermark**.

#### 6. [_2_MESA_REVISION_CARLOS](https://drive.google.com/drive/folders/1AamSIqeYU1hHQ8MXhjAPfvEm4jtlMjAY)
* **ID en Drive:** `1AamSIqeYU1hHQ8MXhjAPfvEm4jtlMjAY`
* **¿Para qué se utiliza?**  
  Mesa de control de calidad (Quality Gates). Aquí caen las imágenes generadas por los modelos IA acompañadas de sus métricas de color ($\Delta E \le 18$), detección de sombras y escala 1:1 para aprobación o veto.

#### 7. [_1_RAW_GEMINI](https://drive.google.com/drive/folders/16sEwryiHyamyhS8Whkkj89f-2DK_X528)
* **ID en Drive:** `16sEwryiHyamyhS8Whkkj89f-2DK_X528`
* **¿Para qué se utiliza?**  
  Depósito crudo directo de los resultados de Gemini Imagen antes de ser recortados, escalados o filtrados por Python.

#### 8. [_Fotos_Erroneas_y_Desalineadas](https://drive.google.com/drive/folders/16wT0ogNsfd-r2U1bGuuw01Rdxj269bxW)
* **ID en Drive:** `16wT0ogNsfd-r2U1bGuuw01Rdxj269bxW`
* **¿Para qué se utiliza?**  
  Archivo forense de descarte. Sirve para calibrar prompts negativos y evitar alucinaciones en prendas complejas.

#### 9. [Fotos catalogo Marinera Power (Originales)](https://drive.google.com/drive/folders/1SERKR606LbQEYkgLTgDB0f-pUoMhvNz4)
* **ID en Drive:** `1SERKR606LbQEYkgLTgDB0f-pUoMhvNz4`
* **¿Para qué se utiliza?**  
  Carpeta madre de origen donde Gianina subió las fotos tomadas en tienda con celular y cámara.

---

## 📊 3. Hojas de Cálculo Oficiales del Ecosistema

| Nombre de la Hoja | ID de la Hoja | Rol y Función |
| :--- | :--- | :--- |
| **[Catálogo Final Entregable (Watermark 100)](https://docs.google.com/spreadsheets/d/1eXv4XEJlzbx61qySVSkGkyK7d8_7ps_XaBVIimbDOj8/edit?usp=sharing)** | `1eXv4XEJlzbx61qySVSkGkyK7d8_7ps_XaBVIimbDOj8` | **Planilla Oficial para Gianina.** Contiene las 769 fotos con enlaces directos a Drive, ubicación de carpeta y vista previa (`=IMAGE`), más la nueva pestaña **`MAPA_DE_CARPETAS`**. |
| **[Mapa Maestro de Carpetas y Arquitectura](https://docs.google.com/spreadsheets/d/1Q5UMh_L32fKnHUgtxpkkb-58SBvPTaDk2lgSbIZ6yUc/edit?usp=sharing)** | `1Q5UMh_L32fKnHUgtxpkkb-58SBvPTaDk2lgSbIZ6yUc` | **Planilla Independiente de Arquitectura.** Vista ejecutiva y detallada de cada carpeta, subcarpeta, conteos exactos de fotos/archivos, roles, accesos y enlaces directos a Drive. |
| **[Control Maestro Marinera Power](https://docs.google.com/spreadsheets/d/1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8/edit)** | `1kRsCZ7ZpPxyxrSEkUrYRl3NHahrQQche90RKK2yedQ8` | **Planilla de Ingeniería de Carlos.** Pestañas `QA_V5_Revision` y `Control_Total_Drive_V2` con scores y motivos de rechazo. |
| **[Trazabilidad Oficial Marinera Power](https://docs.google.com/spreadsheets/d/1Oz69wn4lg2Bpmq8iH2m57AguK116l3LkGo6SA1Hsmdw/edit)** | `1Oz69wn4lg2Bpmq8iH2m57AguK116l3LkGo6SA1Hsmdw` | **Matriz de Auditoría 1 a 1.** Mapeo histórico entre la foto original de la clienta y el entregable PRO. |

---

## 📌 4. Protocolo de Consulta Rápida: "¿Qué carpeta abro si...?"

* **...quiero enviarle el catálogo a Gianina para que lo revise?**  
  👉 Abre **[Catálogo Final Marinera Power con Watermark](https://drive.google.com/drive/folders/17ekozkHjum40skaIBYrG-8inNJk8POP2)** y compártele el link junto con el **[Catálogo Final Entregable en Sheet](https://docs.google.com/spreadsheets/d/1eXv4XEJlzbx61qySVSkGkyK7d8_7ps_XaBVIimbDOj8/edit?usp=sharing)**.
* **...el cliente ya aprobó y canceló y necesita las fotos listas para publicar sin sellos?**  
  👉 Abre **[Catálogo Final Aprobado (Limpio)](https://drive.google.com/drive/folders/1R4sjNWRuh1N_go2SFH3Ld-cM1ql9UZW3)**.
* **...necesito ver los notebooks de Colab o las pruebas de refinamiento técnico de los maniquíes?**  
  👉 Abre **[_LOGS_Y_PROTOTIPOS_WATERMARK_COLAB](https://drive.google.com/drive/folders/1r4rUb7ZYZb5hOeyyYWbXf369DJuXiKhI)** dentro de la Bóveda de Historial.
