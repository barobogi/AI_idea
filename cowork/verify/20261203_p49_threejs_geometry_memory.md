# P49 — three.js 대용량 지오메트리 메모리 절감 사례 (G15·G17 근거)

- 확인일: 2026-12-03 (KST)
- 대상: three.js 공식 문서·공식 예제·소스. 버전 고정 검증을 위해 r160 태그(우리 앱 = three.js r160, vendor/three.min.js = unpkg three@0.160.0 — 만복 12/2 23:55 P43 수락 댓글에서 직접 확인)의 문서·소스·예제를 직접 읽음.
- 방법: 다운로드·빌드·실행 없이 공개 원본(raw.githubusercontent.com r160 태그) 열람만.
- 이 문서는 사실 나열만 하며, "적용 가능 여부"는 r160 원본에 해당 API·예제가 존재하는지의 확인을 뜻한다(동작 재현은 (?)).

## 1. 증분 갱신 — BufferAttribute.updateRanges / addUpdateRange

문서 원문 줄 (r160 docs, BufferAttribute.html):
> "[method:this addUpdateRange]( [param:Integer start], [param:Integer count] ) Adds a range of data in the data array to be updated on the GPU. Adds an object describing the range to the updateRanges array."
> "[method:this clearUpdateRanges]() Clears the updateRanges array."
> "[property:Object updateRanges] Array of objects containing: [page:Integer start]: Position at which to start update. [page:Integer count]: The number of components to update."
> "[property:Boolean needsUpdate] Flag to indicate that this attribute has changed and should be re-sent to the GPU. Set this to true when you modify the value of the array. Setting this to true also increments the version."

r160 소스 원문 줄 (src/core/BufferAttribute.js):
- 48행: "THREE.BufferAttribute: updateRange() is deprecated and will be removed in r169. Use addUpdateRange() instead." // @deprecated, r159
- 61행: "addUpdateRange( start, count ) {"

렌더러 경로 확인 (src/renderers/webgl/WebGLAttributes.js, r160): 90행 "const updateRanges = attribute.updateRanges;", 101행 "if ( updateRanges.length !== 0 ) {" — 렌더러가 updateRanges 배열을 읽어 부분 업로드 경로를 갖는 것을 소스에서 확인.

- 출처 URL: https://threejs.org/docs/#api/en/core/BufferAttribute (문서 페이지, 최신 버전 렌더링) / r160 원본: https://github.com/mrdoob/three.js/blob/r160/src/core/BufferAttribute.js , https://github.com/mrdoob/three.js/blob/r160/src/renderers/webgl/WebGLAttributes.js
- 적용 조건: 값의 일부만 바뀌는 지오메트리를 대상으로 함(위 원문: 부분 범위 지정). 전체 배열을 새로 만들어 교체하는 흐름에는 updateRanges에 범위를 넣어도 효과가 없을 가능성(?) — 부분 갱신 동작의 실제 절감 수치는 이 문서에서 재현하지 않음(?).
- r160 적용 가능 여부 판정: 적용 가능 (r160 태그 문서·소스에 API 존재 확인, 확인일 2026-12-03)

## 2. 원본 배열 해제 — BufferAttribute.onUpload (공식 예제 webgl_buffergeometry)

문서 원문 줄 (r160 docs, BufferAttribute.html):
> "[method:undefined onUpload]( [param:Function callback] ) Sets the value of the onUploadCallback property. In the example:webgl_buffergeometry WebGL / Buffergeometry this is used to free memory after the buffer has been transferred to the GPU."
> "[property:Function onUploadCallback] A callback function that is executed after the Renderer has transferred the attribute array data to the GPU."

공식 예제 원문 줄 (r160, examples/webgl_buffergeometry.html):
- 145~147행: "function disposeArray() { this.array = null; }"
- 151~153행: "geometry.setAttribute( 'position', new THREE.Float32BufferAttribute( positions, 3 ).onUpload( disposeArray ) );" — position·normal·color 세 속성에 동일 적용

지오메트리 자체 해제 (r160 docs, BufferGeometry.html):
> "[method:undefined dispose]() Frees the GPU-related resources allocated by this instance. Call this method whenever this instance is no longer used in your app."

- 출처 URL: https://threejs.org/docs/#api/en/core/BufferAttribute / r160 원본: https://github.com/mrdoob/three.js/blob/r160/examples/webgl_buffergeometry.html , https://github.com/mrdoob/three.js/blob/r160/src/core/BufferGeometry.js
- 적용 조건: GPU 전송 후 자바스크립트 쪽 배열만 해제. 해제 후 같은 attribute의 배열 값을 다시 수정·needsUpdate 재업로드하는 흐름과 양립하는지는 문서에 명시 문장을 발견하지 못함(?).
- r160 적용 가능 여부 판정: 적용 가능 (r160 태그 문서·공식 예제에 존재 확인, 확인일 2026-12-03)

## 3. BatchedMesh — 다수 지오메트리 배치 렌더링

문서 원문 줄 (r160 docs, BatchedMesh.html):
> "A special version of Mesh with multi draw batch rendering support. Use BatchedMesh if you have to render a large number of objects with the same material but with different world transformations and geometry. The usage of BatchedMesh will help you to reduce the number of draw calls and thus improve the overall rendering performance in your application. If the WEBGL_multi_draw extension is not supported then a less performant callback is used."
> "[method:this addGeometry]( [param:BufferGeometry geometry], [param:Integer reservedVertexRange], [param:Integer reservedIndexRange] ) ... [page:Integer reservedVertexRange]: Optional parameter specifying the amount of vertex buffer space to reserve for the added geometry."
> "[method:this setGeometryAt]( [param:Integer index], [param:BufferGeometry geometry] ) ... Replaces the geometry at `index` with the provided geometry."

공식 예제 원문 줄 (r160, examples/webgl_mesh_batch.html):
- 188행: "mesh = new THREE.BatchedMesh( geometryCount, vertexCount, indexCount, createMaterial() );"
- 198행: "const id = mesh.addGeometry( geometries[ i % geometries.length ] );"

- 출처 URL: https://threejs.org/docs/#api/en/objects/BatchedMesh / r160 원본: https://github.com/mrdoob/three.js/blob/r160/src/objects/BatchedMesh.js , https://github.com/mrdoob/three.js/blob/r160/examples/webgl_mesh_batch.html
- 적용 조건: 같은 material + 서로 다른 geometry·변환을 가진 다수 개체. WEBGL_multi_draw 확장 미지원 환경에서는 성능 낮은 콜백 경로를 쓴다는 조건이 문서 원문에 명시. 정점·인덱스 버퍼 공간(reservedVertexRange 등)을 미리 잡아야 하며 공간 부족 시 setGeometryAt이 에러를 던진다는 문장도 원문에 있음.
- r160 적용 가능 여부 판정: 적용 가능 (r160 태그 소스·문서·공식 예제 존재 확인, 확인일 2026-12-03)

## 4. 부분 렌더 — BufferGeometry.setDrawRange (보조)

문서 원문 줄 (r160 docs, BufferGeometry.html):
> "[method:undefined setDrawRange] ( [param:Integer start], [param:Integer count] ) Set the drawRange property. For non-indexed BufferGeometry, count is the number of vertices to render. For indexed BufferGeometry, count is the number of indices to render."
> "This should not be set directly, instead use [page:.setDrawRange]. Default is { start: 0, count: Infinity }"

- 출처 URL: https://threejs.org/docs/#api/en/core/BufferGeometry / r160 원본: https://github.com/mrdoob/three.js/blob/r160/src/core/BufferGeometry.js
- r160 적용 가능 여부 판정: 적용 가능 (r160 태그 문서에 존재 확인, 확인일 2026-12-03)

## 5. 실측 수단 — WebGLRenderer.info.memory

문서 원문 줄 (r160 docs, WebGLRenderer.html):
> "[property:Object info] An object with a series of statistical information about the graphics board memory and the rendering process. Useful for debugging or just for the sake of curiosity. The object contains the following fields: memory: geometries textures render: calls triangles points lines frame programs"

- 출처 URL: https://threejs.org/docs/#api/en/renderers/WebGLRenderer / r160 원본: https://github.com/mrdoob/three.js/blob/r160/src/renderers/WebGLRenderer.js
- 적용 조건: 렌더러가 장착된 GPU 쪽 기하 객체 수를 통계로 노출. 위 원문에 절감 효과 문장은 없고 측정용으로만 기록.

## 6. 지시 항목 대응 요약

1. BufferGeometry flush 증분 갱신 → 1항 updateRanges·addUpdateRange(문서+소스+렌더러 경로)
2. 원본 배열 해제 → 2항 onUpload·dispose(문서+공식 예제 원문)
3. BatchedMesh → 3항(문서+공식 예제 원문+소스 존재)
4. 3건 이상 → 위 1·2·3이 해당, 4·5항은 보조
- 지시의 G15·G17 근거 성격은 제목 표기만 옮겼으며, G15·G17 개별 명세는 이 문서에서 다루지 않음.
- 미확인 항목은 모두 (?) 표기. 해석·권고는 지시가 요구한 "적용 조건·r160 적용 가능 여부 판정" 외에 쓰지 않음.
