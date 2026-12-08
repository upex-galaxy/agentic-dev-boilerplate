import { expect, test } from 'bun:test';
import { CI_JUDGE_MEASURE } from './ci-judge-measure';

test('ci judge measure constant', () => expect(CI_JUDGE_MEASURE).toBe('edd-ci-judge-measure'));
